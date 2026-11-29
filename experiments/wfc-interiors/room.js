'use strict';
// FrontierWeave experiment: original synthetic sample and walkability validation.
const Model = require('./vendor/overlapping-model');
function validate(grid) {
  const bad = reason => ({ok: false, reason});
  if (!Array.isArray(grid) || grid.length < 3 || grid.some(r => typeof r !== 'string' || r.length !== grid[0].length)) return bad('shape');
  const w = grid[0].length, h = grid.length, doors = [], floor = [];
  if (w < 3) return bad('shape');
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
    const c = grid[y][x], edge = x === 0 || y === 0 || x === w-1 || y === h-1;
    if (!'#.D'.includes(c) || (edge && !'#D'.includes(c)) || (!edge && c === 'D')) return bad('boundary');
    if (c === 'D') doors.push([x,y]);
    if (c !== '#') floor.push([x,y]);
  }
  if (doors.length !== 2 || !floor.length) return bad('doors');
  const seen = new Set(), queue = [doors[0]];
  for (let i = 0; i < queue.length; i++) {
    const [x,y] = queue[i], k = x+','+y;
    if (seen.has(k)) continue;
    seen.add(k);
    for (const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]) {
      const a=x+dx,b=y+dy;
      if (a>=0 && b>=0 && a<w && b<h && grid[b][a]!=='#' && !seen.has(a+','+b)) queue.push([a,b]);
    }
  }
  return seen.size === floor.length ? {ok:true,walkable:seen.size} : bad('disconnected');
}
function generate(seed, width=14, height=10) {
  if (!Number.isInteger(seed) || seed<0 || seed>0xffffffff) throw new RangeError('uint32 seed required');
  if (![width,height].every(n=>Number.isInteger(n)&&n>=4&&n<=64)) throw new RangeError('dimensions 4..64 required');
  let state=seed>>>0;
  const random=()=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return state/4294967296;};
  // Original 7x7 sample: white floor and one black pillar. No third-party art.
  const sample=new Uint8Array(7*7*4);
  for(let y=0;y<7;y++) for(let x=0;x<7;x++){
    const i=4*(y*7+x), c=(x===3&&y===3)?0:255;
    sample[i]=sample[i+1]=sample[i+2]=c;sample[i+3]=255;
  }
  const model=new Model(sample,7,7,3,width,height,true,true,8);
  if(!model.generate(random)) return {seed,width,height,status:'contradiction'};
  const pixels=model.graphics();
  const grid=['#'.repeat(width+2)];
  for(let y=0;y<height;y++){
    let row='#';
    for(let x=0;x<width;x++) row+=pixels[4*(y*width+x)]===0?'#':'.';
    grid.push(row+'#');
  }
  grid.push('#'.repeat(width+2));
  const door=Math.floor(width/2)+1;
  grid[0]=grid[0].slice(0,door)+'D'+grid[0].slice(door+1);
  grid[height+1]=grid[height+1].slice(0,door)+'D'+grid[height+1].slice(door+1);
  const check=validate(grid);
  return {seed,width,height,status:check.ok?'accepted':'rejected',grid,validation:check};
}
module.exports={generate,validate};
if(require.main===module) {
  const seed=process.argv[2]===undefined?42:Number(process.argv[2]);
  const result=generate(seed);
  process.stdout.write(JSON.stringify(result,null,2)+'\n');
  if(result.status!=='accepted') process.exitCode=1;
}

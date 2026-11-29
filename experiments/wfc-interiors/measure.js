'use strict';
const {generate,validate}=require('./room');
const {performance}=require('node:perf_hooks');
const fs=require('node:fs');
const crypto=require('node:crypto');
const path=require('node:path');
const source=JSON.parse(fs.readFileSync(path.join(__dirname,'vendor','SOURCE.json')));
for(const [file,expected] of Object.entries(source.sha256)){
  const actual=crypto.createHash('sha256').update(fs.readFileSync(path.join(__dirname,'vendor',file))).digest('hex');
  if(actual!==expected) throw new Error('vendor bytes changed: '+file);
}
const started=new Date().toISOString(), results=[];
for(let seed=1;seed<=100;seed++){
  const begin=performance.now(),room=generate(seed),ms=performance.now()-begin;
  const replay=generate(seed);
  if(JSON.stringify(room)!==JSON.stringify(replay)) throw new Error('replay mismatch '+seed);
  if(room.status==='accepted'&&!validate(room.grid).ok) throw new Error('invalid accepted '+seed);
  results.push({seed,status:room.status,ms,grid:room.grid??null,reason:room.validation?.reason??null});
}
const accepted=results.filter(r=>r.status==='accepted'), times=results.map(r=>r.ms).sort((a,b)=>a-b);
const report={schema:'frontierweave.wfc-experiment/1',started,node:process.version,platform:process.platform,arch:process.arch,upstream_commit:source.commit,
  workload:{seeds:'1..100',interior_width:14,interior_height:10,sample:'original 7x7 binary floor/pillar',gpu_used:false,attempts_per_seed:1},
  summary:{attempted:100,accepted:accepted.length,rejected:results.filter(r=>r.status==='rejected').length,contradiction:results.filter(r=>r.status==='contradiction').length,
    unique_accepted:new Set(accepted.map(r=>r.grid.join('\n'))).size,replay_checks:100,p50_ms:times[49],p95_ms:times[94],max_ms:times[99]},
  limits:'CPU 2D pattern experiment only. No AI inference, game integration, furniture, room semantics, persistence or GPU benchmark. Rejected results are never repaired or retried silently.',
  results};
const text=JSON.stringify(report,null,2)+'\n';
if(process.argv[2]) fs.writeFileSync(process.argv[2],text,{flag:'wx'});else process.stdout.write(text);
if(process.argv[2]) console.log(JSON.stringify({output:process.argv[2],...report.summary}));


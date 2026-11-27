"""Original box-mesh glTF 2.0 export. No third-party game assets."""
import base64, json, struct
from pathlib import Path

def export_gltf(layout,path):
    vertices=[(-.5,-.5,-.5),(.5,-.5,-.5),(.5,.5,-.5),(-.5,.5,-.5),
              (-.5,-.5,.5),(.5,-.5,.5),(.5,.5,.5),(-.5,.5,.5)]
    indices=[0,2,1,0,3,2,4,5,6,4,6,7,0,1,5,0,5,4,3,7,6,3,6,2,0,4,7,0,7,3,1,2,6,1,6,5]
    pos=b"".join(struct.pack("<fff",*v) for v in vertices)
    raw=pos+struct.pack("<"+"H"*len(indices),*indices)
    w,d=layout["footprint"];nodes=[]
    def box(name,x,y,z,sx,sy,sz):
        nodes.append({"name":name,"mesh":0,"translation":[x,y,z],"scale":[sx,sy,sz]})
    box("floor",w/2,-.1,d/2,w,.2,d)
    box("north",w/2,1.4,0,w,2.8,.12)
    box("south",w/2,1.4,d,w,2.8,.12)
    box("east",w,1.4,d/2,.12,2.8,d)
    # Exterior entry opens into the central hall, at x=0.
    half=(d-1.2)/2
    box("west-a",0,1.4,half/2,.12,2.8,half)
    box("west-b",0,1.4,d-half/2,.12,2.8,half)
    for r in layout["rooms"]:
        x,z,rw,rd=r["rect"];doorx,doorz=r["door"]
        gap=next((door["width"] for door in layout["doors"] if r["id"] in door["connects"]),1.0)
        left=doorx-gap/2-x;right=x+rw-doorx-gap/2
        if gap<=0 or left<0 or right<0:raise ValueError("room door lies outside its wall")
        if left:box(r["id"]+"-door-left",x+left/2,1.4,doorz,left,2.8,.1)
        if right:box(r["id"]+"-door-right",x+rw-right/2,1.4,doorz,right,2.8,.1)
        if x>0:box(r["id"]+"-divider",x,1.4,z+rd/2,.1,2.8,rd)
        for i,f in enumerate(r["furniture"]):
            fx,fz,fw,fd=f["rect"]
            box(r["id"]+f"-furniture-{i}",fx+fw/2,.4,fz+fd/2,fw,.8,fd)
    doc={"asset":{"version":"2.0","generator":"FrontierWeave original-box exporter"},
         "scene":0,"scenes":[{"nodes":list(range(len(nodes)))}],"nodes":nodes,
         "meshes":[{"primitives":[{"attributes":{"POSITION":0},"indices":1,"material":0}]}],
         "materials":[{"pbrMetallicRoughness":{"baseColorFactor":[.22,.6,.56,1],"metallicFactor":0,"roughnessFactor":.8},"doubleSided":True}],
         "buffers":[{"byteLength":len(raw),"uri":"data:application/octet-stream;base64,"+base64.b64encode(raw).decode()}],
         "bufferViews":[{"buffer":0,"byteOffset":0,"byteLength":len(pos),"target":34962},
                        {"buffer":0,"byteOffset":len(pos),"byteLength":len(raw)-len(pos),"target":34963}],
         "accessors":[{"bufferView":0,"componentType":5126,"count":8,"type":"VEC3","min":[-.5,-.5,-.5],"max":[.5,.5,.5]},
                      {"bufferView":1,"componentType":5123,"count":len(indices),"type":"SCALAR"}]}
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(doc,indent=2),encoding="utf8")
    return doc

"""Deterministic procedural baseline; no AI inference is executed."""
import hashlib, math, random

PURPOSES = ("bedroom", "living", "kitchen", "workshop", "study")

def dimension(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or not 8 <= value <= 1000:
        raise ValueError("footprint dimensions must be finite metres in [8,1000]")
    return float(value)

def generate(building_id, seed, width=18, depth=14, intents=None):
    if not isinstance(building_id, str) or not building_id or len(building_id)>128:
        raise ValueError("building_id must be a bounded nonempty string")
    if isinstance(seed,bool) or not isinstance(seed,int) or not 0<=seed<2**63:
        raise ValueError("seed must be an integer in [0,2**63)")
    width,depth=dimension(width),dimension(depth)
    if intents is not None and (not isinstance(intents,list) or not 1<=len(intents)<=16 or any(p not in PURPOSES for p in intents)):
        raise ValueError("intent list must contain only registered room purposes")
    digest=hashlib.sha256(f"{building_id}:{seed}:layout-v1".encode()).digest()
    rng=random.Random(int.from_bytes(digest,"big"))
    columns=rng.randint(2,min(4,int(width//4)))
    rw=width/columns; rd=(depth-2)/2
    rooms=[]; doors=[{"connects":["outside","hall"],"at":[0,depth/2],"width":1.2}]
    for row in range(2):
        for col in range(columns):
            i=row*columns+col; rid=f"room-{i}"
            x=col*rw; z=0.0 if row==0 else rd+2
            doorway=[x+rw/2,rd if row==0 else rd+2]
            furniture_z=0.4 if row==0 else depth-1.4
            purpose=intents[i%len(intents)] if intents else rng.choice(PURPOSES)
            rooms.append({"id":rid,"purpose":purpose,"rect":[x,z,rw,rd],"door":doorway,
                          "furniture":[{"asset":"original-box","rect":[x+0.4,furniture_z,min(1.2,rw-0.8),1.0]}]})
            doors.append({"connects":["hall",rid],"at":doorway,"width":1.0})
    return {"schema":"frontierweave.layout/1","generator":"corridor-v1","building_id":building_id,
            "seed":seed,"footprint":[width,depth],"hall":[0,rd,width,2.0],"rooms":rooms,"doors":doors,
            "inference_executed":False}

class DwellTrigger:
    def __init__(self,dwell_ms=2000):
        if isinstance(dwell_ms,bool) or not isinstance(dwell_ms,(int,float)) or not math.isfinite(dwell_ms) or dwell_ms<=0:
            raise ValueError("positive dwell_ms required")
        self.dwell_ms=dwell_ms
        self.building_id=None; self.since=None; self.last=None
    def observe(self,building_id,near,now_ms):
        if not isinstance(near,bool) or isinstance(now_ms,bool) or not isinstance(now_ms,(int,float)) or not math.isfinite(now_ms):
            raise ValueError("boolean near and finite monotonic time required")
        if self.last is not None and now_ms<self.last:
            raise ValueError("clock moved backwards")
        self.last=now_ms
        if not near:
            self.building_id=None;self.since=None
            return False
        if building_id!=self.building_id or self.since is None:
            self.building_id=building_id;self.since=now_ms
        return now_ms-self.since>=self.dwell_ms

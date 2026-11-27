"""Single-player reference economy; integer cents, atomic persistent commands."""
import hashlib, json, sqlite3
from contextlib import closing
from pathlib import Path

def canonical(value):
    return json.dumps(value,sort_keys=True,separators=(",",":"),allow_nan=False)

def integer(value,limit=100):
    if isinstance(value,bool) or not isinstance(value,int) or not 1<=value<=limit:
        raise ValueError(f"quantity must be an integer in [1,{limit}]")
    return value

def validate(action,args):
    expected={"buy":{"property"},"produce":{"ticks"},"sell":{"units"}}
    if action not in expected or not isinstance(args,dict) or set(args)!=expected[action]:
        raise ValueError("unknown action or unexpected/missing arguments")
    if action=="buy":
        if args["property"]!="workshop":raise ValueError("unknown property")
    else:integer(args["ticks" if action=="produce" else "units"])

class Economy:
    def __init__(self,path):
        self.path=Path(path);self.path.parent.mkdir(parents=True,exist_ok=True)
        with closing(sqlite3.connect(self.path,timeout=5)) as db, db:
            db.execute("CREATE TABLE IF NOT EXISTS economy (id INTEGER PRIMARY KEY CHECK(id=1), body TEXT NOT NULL)")
            db.execute("CREATE TABLE IF NOT EXISTS commands (id TEXT PRIMARY KEY, fingerprint TEXT NOT NULL, result TEXT NOT NULL)")
            initial={"cash_cents":100000,"owned":False,"ore":10,"energy":10,"goods":0,"ticks":0}
            db.execute("INSERT OR IGNORE INTO economy VALUES (1,?)",(canonical(initial),))
    def state(self):
        with closing(sqlite3.connect(self.path,timeout=5)) as db, db:
            return json.loads(db.execute("SELECT body FROM economy WHERE id=1").fetchone()[0])
    def execute(self,command_id,action,args=None):
        if not isinstance(command_id,str) or not command_id or len(command_id)>128:
            raise ValueError("bounded nonempty command id required")
        validate(action,args)
        fingerprint=hashlib.sha256(canonical([action,args]).encode()).hexdigest()
        with closing(sqlite3.connect(self.path,timeout=5)) as db, db:
            db.execute("BEGIN IMMEDIATE")
            old=db.execute("SELECT fingerprint,result FROM commands WHERE id=?",(command_id,)).fetchone()
            if old:
                if old[0]!=fingerprint:raise ValueError("command id reused with different payload")
                result=json.loads(old[1]);result["replayed"]=True
                return result
            state=json.loads(db.execute("SELECT body FROM economy WHERE id=1").fetchone()[0])
            if action=="buy":
                if state["owned"] or state["cash_cents"]<30000:
                    raise ValueError("already owned or insufficient cash")
                state["cash_cents"]-=30000;state["owned"]=True
            elif action=="produce":
                n=args["ticks"]
                if not state["owned"] or state["ore"]<2*n or state["energy"]<n or state["cash_cents"]<100*n:
                    raise ValueError("ownership or resources insufficient; no partial production")
                state["ore"]-=2*n;state["energy"]-=n;state["goods"]+=n
                state["cash_cents"]-=100*n;state["ticks"]+=n
            else:
                n=args["units"]
                if not state["owned"] or state["goods"]<n:
                    raise ValueError("insufficient sale inventory")
                state["goods"]-=n;state["cash_cents"]+=500*n
            result={"schema":"frontierweave.command/1","command_id":command_id,"action":action,
                    "state":state,"replayed":False}
            db.execute("UPDATE economy SET body=? WHERE id=1",(canonical(state),))
            db.execute("INSERT INTO commands VALUES (?,?,?)",(command_id,fingerprint,canonical(result)))
        return result

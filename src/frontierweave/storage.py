"""SQLite layout cache, with explicit spec-conflict rejection."""
import json, sqlite3
from contextlib import closing
from pathlib import Path
from .interiors import generate

class LayoutStore:
    def __init__(self,path):
        self.path=Path(path)
        self.path.parent.mkdir(parents=True,exist_ok=True)
        with closing(sqlite3.connect(self.path,timeout=5)) as db, db:
            db.execute("CREATE TABLE IF NOT EXISTS layouts (id TEXT PRIMARY KEY,spec TEXT NOT NULL,body TEXT NOT NULL)")
    def get_or_create(self,building_id,seed,width=18,depth=14):
        # Validate request even on a cache hit.
        layout=generate(building_id,seed,width,depth)
        spec=json.dumps([layout["generator"],seed,layout["footprint"]],sort_keys=True)
        with closing(sqlite3.connect(self.path,timeout=5)) as db, db:
            db.execute("BEGIN IMMEDIATE")
            row=db.execute("SELECT spec,body FROM layouts WHERE id=?",(building_id,)).fetchone()
            if row:
                if row[0]!=spec:
                    raise ValueError("saved building spec conflicts; explicit migration required")
                return json.loads(row[1])
            db.execute("INSERT INTO layouts VALUES (?,?,?)",(building_id,spec,json.dumps(layout,sort_keys=True)))
        return layout

# Created and owned by Shoukhin.
import json,re
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit:raise ValueError("invalid text")
    return x
import sqlite3,difflib
def run(d,db=":memory:"):
    c=sqlite3.connect(db,timeout=5);c.row_factory=sqlite3.Row
    try:
        c.execute("CREATE TABLE IF NOT EXISTS revisions(name TEXT,version INTEGER,body TEXT NOT NULL,review TEXT NOT NULL DEFAULT 'unreviewed',PRIMARY KEY(name,version))");c.commit();out=[]
        with c:
            c.execute("BEGIN IMMEDIATE")
            for x in rows(d["operations"],100):
                a=x["action"];name=ident(x["name"])
                if a=="save":
                    body=text(x["text"],20000);v=c.execute("SELECT coalesce(max(version),0)+1 FROM revisions WHERE name=?",(name,)).fetchone()[0]
                    if v>1000:raise ValueError("revision limit")
                    c.execute("INSERT INTO revisions(name,version,body) VALUES(?,?,?)",(name,v,body));out.append({"saved":v})
                elif a=="review":
                    v=num(x["version"],1,1000);s=x["state"]
                    if s not in ("accepted","rejected","unreviewed"):raise ValueError("invalid review")
                    if c.execute("UPDATE revisions SET review=? WHERE name=? AND version=?",(s,name,v)).rowcount!=1:raise ValueError("missing revision")
                    out.append({"reviewed":v,"state":s})
                elif a=="list":
                    out.append({"revisions":[dict(r) for r in c.execute("SELECT version,review FROM revisions WHERE name=? ORDER BY version",(name,))]})
                elif a=="diff":
                    bodies=[]
                    for v in (num(x["left"],1,1000),num(x["right"],1,1000)):
                        r=c.execute("SELECT body FROM revisions WHERE name=? AND version=?",(name,v)).fetchone()
                        if not r:raise ValueError("missing revision")
                        bodies.append(r[0].splitlines())
                    diff="\n".join(difflib.unified_diff(*bodies,fromfile="left",tofile="right",lineterm=""))
                    if len(diff)>50000:raise ValueError("diff limit")
                    out.append({"diff":diff})
                else:raise ValueError("unknown action")
            if len(json.dumps(out))>1000000:raise ValueError("output limit")
        return {"results":out}
    finally:c.close()

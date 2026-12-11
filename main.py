from __future__ import annotations
import argparse,hashlib,json
from pathlib import Path
REQUIRED={"id","prompt","reference"}
def validate(rows):
 errors=[]; seen=set(); duplicates=[]
 for n,row in enumerate(rows,1):
  missing=sorted(REQUIRED-row.keys())
  if missing: errors.append({"line":n,"error":"missing_fields","fields":missing}); continue
  key=" ".join(str(row["prompt"]).lower().split())
  if key in seen: duplicates.append({"line":n,"prompt":row["prompt"]})
  seen.add(key)
  if not str(row["prompt"]).strip() or not str(row["reference"]).strip(): errors.append({"line":n,"error":"empty_prompt_or_reference"})
 return {"records":len(rows),"errors":errors,"duplicates":duplicates,"valid":not errors and not duplicates}
def split_rows(rows,seed=17):
 buckets={"train":[],"dev":[],"test":[]}
 for row in rows:
  h=int(hashlib.sha256((str(seed)+str(row.get("id"))).encode()).hexdigest()[:8],16)/0xffffffff
  buckets["train" if h<.8 else "dev" if h<.9 else "test"].append(row)
 return buckets
def read(path): return [json.loads(x) for x in Path(path).read_text().splitlines() if x.strip()]
def main():
 p=argparse.ArgumentParser(); s=p.add_subparsers(dest="cmd",required=True); v=s.add_parser("validate"); v.add_argument("file"); q=s.add_parser("split"); q.add_argument("file"); q.add_argument("--output-dir",default="splits"); q.add_argument("--seed",type=int,default=17); a=p.parse_args(); rows=read(a.file)
 if a.cmd=="validate": print(json.dumps(validate(rows),indent=2))
 else:
  out=Path(a.output_dir); out.mkdir(parents=True,exist_ok=True)
  for name,items in split_rows(rows,a.seed).items(): (out/f"{name}.jsonl").write_text("".join(json.dumps(x)+"\n" for x in items))
  print(json.dumps({k:len(v) for k,v in split_rows(rows,a.seed).items()},indent=2))
if __name__=="__main__":main()

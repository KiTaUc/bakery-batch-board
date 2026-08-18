import argparse,json
from datetime import datetime,timedelta
from pathlib import Path
def plan(batches):
 out=[]
 for b in batches:
  ready=datetime.fromisoformat(b['ready_at']); bake=int(b['bake_minutes']); prep=int(b['prep_minutes']); out.append({**b,'bake_at':(ready-timedelta(minutes=bake)).isoformat(timespec='minutes'),'prep_at':(ready-timedelta(minutes=bake+prep)).isoformat(timespec='minutes')})
 return sorted(out,key=lambda x:x['prep_at'])
def main():
 p=argparse.ArgumentParser(); s=p.add_subparsers(dest='cmd',required=True); a=s.add_parser('plan'); a.add_argument('file',type=Path); x=p.parse_args(); print(json.dumps(plan(json.loads(x.file.read_text(encoding='utf-8'))),ensure_ascii=False,indent=2))
if __name__=='__main__':main()

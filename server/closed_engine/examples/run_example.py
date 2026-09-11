from pathlib import Path
from pfi_engine import PFIEngine
root=Path(__file__).resolve().parents[1]
e=PFIEngine(root/'pfi_registry_v1.1.1.json')
r={cid:5 for cid in e.constructs}; r['CP1']=0
o=e.assess(r)
print(o['published_result'],o['classification'])
for x in o['examination_agenda']: print(x['topic_id'],x['md_id'],[p['source_family'] for p in x['provenance']])

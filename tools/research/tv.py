"""Every variant's distance and first differences: tv.py TEMPLATE [N] (groups variants with the same code)."""
import sys, re; sys.path[:0]=['tools','tools/research']
from pathlib import Path
import tpl as t, struct
from check import compile_texts, reloc_masks
from common import Object
src=Path(sys.argv[1]).read_text(); N=int(sys.argv[2]) if len(sys.argv)>2 else 12
m=re.search(r'^// flags: (.*)$',src,re.M); fl=(m.group(1) if m else t.HK).split()
a=int(re.search(r'^// for: *(\w+)',src,re.M).group(1),16)
vs=t.expand(re.sub(r'^// for: .*\n','',src,flags=re.M)); ch=list(t.CH)
tx={i:t.subst(v.replace('//BODY\n',''),a) for i,v in enumerate(vs)}
G={}
for i,r in compile_texts(tx,fl).items():
    if isinstance(r,str): G.setdefault((9,r[:200]),[]).append(ch[i]); continue
    s=t.score(Object(r),a,t.aliases(tx[i])); ob=Object(r)
    b=ob.section_bytes(s[3])[s[4]:s[4]+s[5]] if s[6] else b''
    G.setdefault((round(s[2],3),b),[]).append(ch[i])
def common(v): return [sorted({x[k] for x in v}) for k in range(len(v[0]))] if v[0] else []
for k,v in sorted(G.items(),key=lambda x:x[0][0])[:N]: print(k[0],len(v),common(v), k[1] if k[0]==9 else '')

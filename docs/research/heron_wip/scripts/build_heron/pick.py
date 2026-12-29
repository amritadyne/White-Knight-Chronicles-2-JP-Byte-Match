# pick.py OUTDIR FILE..: writes the best variant of each template, without choices
import sys,re,os; sys.path.insert(0,'tools/research'); sys.path.insert(0,'tools')
import tpl
from tpl import *
from pathlib import Path
out=Path(sys.argv[1]); out.mkdir(parents=True,exist_ok=True)
for p in sys.argv[2:]:
    src=Path(p).read_text(); ad=int(re.search(r'^// for: (\S+)',src,re.M).group(1),16); fl=re.search(r'^// flags: (.*)',src,re.M)
    head=''.join(re.findall(r'^// (?:for|flags): .*\n',src,re.M))
    body=re.sub(r'^// (for|flags): .*\n','',src,flags=re.M).replace('//BODY\n','')
    vs=expand(body); T={i:subst(v,ad) for i,v in enumerate(vs)}
    R=compile_texts(T,(fl.group(1) if fl else '-O2').split())
    s=sorted((score(Object(r),ad,aliases(T[i]))[2],i) for i,r in R.items() if not isinstance(r,str))
    if s: (out/('%08x.cpp'%ad)).write_text(head+'//BODY\n'+vs[s[0][1]]); print('%08x'%ad,round(s[0][0],3))

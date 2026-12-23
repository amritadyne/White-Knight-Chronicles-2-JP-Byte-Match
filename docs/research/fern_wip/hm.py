# hm.py FILE.cpp: every fn_ defined in a hand file against the original (score 0 = exact)
import sys,re; sys.path.insert(0,'tools'); from beam import *; from check import reloc_masks
R.init() if hasattr(R,'init') else None
P._worker_init(); F_=load_functions(); o=Original(); t=open(sys.argv[1]).read()
r=compile_texts({'t':t},{'t':P.flags_at(int(re.search(r'fn_([0-9a-f]{8})',t).group(1),16))})['t']
if isinstance(r,str): print(r[:900]); sys.exit()
ob=Object(r); seen=set()
for n,sec,st,sz in ob.functions():
    m=re.search(r'fn_([0-9a-f]{8})$',n)
    if not m or int(m.group(1),16) in seen: continue
    a=int(m.group(1),16)
    if a not in F_: continue
    seen.add(a); s=R.score(ob.section_bytes(sec)[st:st+sz],o.read(a,F_[a]),reloc_masks(ob,sec,st,sz)); print('%08x'%a,s[0],s[2],sz,F_[a])

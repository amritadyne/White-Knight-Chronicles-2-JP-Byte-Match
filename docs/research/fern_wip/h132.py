from h69 import *
import re
from common import *
T={}
b=open('build/try/ke/s_g.cpp').read(); g0='G* m = M; if (!stub_0045e48c(m)) return 0; '; assert g0 in b
W={'a':(g0,'return 1; }'),'b':('G* m = M; int ret; if (OK) { ','ret = 1; } else ret = 0; return ret; }'),'c':('G* m = M; int ret = 0; if (OK) { ','ret = 1; } return ret; }'),'d':('G* m = M; if (OK) { ','return 1; } return 0; }'),'e':('G* m = M; if (OK) { ','return 1; } else return 0; }'),'f':('G* m = M; int ret; if (!OK) { ret = 0; } else { ','ret = 1; } return ret; }'),'g':('G* m = M; int ret; if (!OK) { ret = 0; goto out; } ','ret = 1; out: return ret; }'),'h':('G* m = M; bool ret = false; if (OK) { ','ret = true; } return ret; }')}
for (w,(h,e)),(ty,ok),rt,wr in itertools.product(W.items(),(('bool','stub_0045e48c(m)'),('int','(u8)stub_0045e48c(m)'),('int','((u32)stub_0045e48c(m) & 0xff) != 0'),('u8','stub_0045e48c(m)')),('int','bool'),(0,1)):
    c=b.replace(g0,h.replace('OK',ok)).replace('return 1; }',e,1).replace('bool stub_0045e48c(G* m) { bool r;',f'{ty} stub_0045e48c(G* m) {{ {ty} r;').replace('inline bool sort_it',f'inline {rt} sort_it')
    if not wr: 
        c=c.replace(f'static inline {rt} sort_it() {{','extern "C" int fn_00462968() {'); c=re.sub(r'\n[^\n]*return sort_it\(\); \}','',c)
    T[f'{w}{ty}{ok[0]}{ok[-1]}{rt}{wr}']=c
import struct
from beam import compile_texts
import permute as P
r=compile_texts(T,{k:P.flags_at(0x462968) for k in T})
from beam import *
for k,x in r.items():
    if isinstance(x,str): print(k,x[:100]); continue
    ob=Object(x)
    for n,sec,st,sz in ob.functions():
        if n=='.fn_00462968':
            w=struct.unpack('>%dI'%(sz//4),ob.section_bytes(sec)[st:st+sz]); 
            i=w.index(0x5463063e) if 0x5463063e in w else 0
            if w[i-1]==0x38000000: print(k,sz)
print(sorted((x[0],x[1]) for x in E3(0x462968,T))[:5])
open('build/try/ke/s_h.cpp','w').write(T['hbools)int0'])
K=[k for k in T if k.startswith('hint(0')]; print(K); open('build/try/ke/s_j.cpp','w').write(T[K[0]])

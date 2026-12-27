import os
S=os.environ['S']
from rp1 import *
a='00b3fbc8'; b=open(S+'/u2/last_00b3fbc8.cpp').read(); c=open(S+'/gm/o3_00b3f87c.cpp').read()
i=c.index('struct Jq {'); j=c.index('\n',i); print(c[i:j])
V=[]
i2=b.index('struct Jq {'); j2=b.index('\n',i2); base=b[:i2]; tail=b[j2+1:]
bodies=[c[i:j],b[i2:j2]]
import re
for J in bodies+[x.replace('void* get(','void* gg(')+' ' for x in bodies]:
 for K in (J,J.replace('return q;','return (void*)p;'),J.replace('return (void*)p;','return q;'),J.replace('void* get(','u32 get(').replace('return q;','return (u32)q;').replace('return (void*)p;','return p;')):
  for t in ('void* p = o->q->get((n + 639) & ~127u); fn_00bc8580(p, s, n); R* r = o->q->r; return (void*)((u32)p - r->b + r->x4);','u32 p = (u32)o->q->get((n + 639) & ~127u); fn_00bc8580((void*)p, s, n); R* r = o->q->r; return (void*)(p - r->b + r->x4);','Jq* q = o->q; u32 p = (u32)q->get((n + 639) & ~127u); fn_00bc8580((void*)p, s, n); R* r = o->q->r; return (void*)(p - r->b + r->x4);','const u32 p = (u32)o->q->get((n + 639) & ~127u); fn_00bc8580((void*)p, s, n); return o->q->off(p);','fn_00bc8580(XX) ;'):
   if 'XX' in t: continue
   for sc in ('void* s','const void* s','u32 s'):
    t2=t if sc!='u32 s' else t.replace(', s,',', (void*)s,')
    k=K.replace('u32 p;','u32 p; void* off(u32 a) { return (void*)(a - r->b + r->x4); }',1)
    V.append(base+k.replace('gg(','get(')+'\nstruct Ow { u32 z[3]; Jq* q; }; void* f(Ow* o, %s, u32 n) { %s }\n// as ._Z1fP2Ow%sj 00b3fbc8\n'%(sc,t2,{'void* s':'Pv','const void* s':'PKv','u32 s':'j'}[sc]))
V=list(dict.fromkeys(V)); go(a,V)

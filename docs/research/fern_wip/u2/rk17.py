from rf1 import *
import tryd
s0=open(S+'/u2/rk16.py').read(); exec(s0[s0.index("s0=open"):s0.index("CP={")])
V=[];N=[]
for qi,cp in ((1,'o->d = s->d; o->a = s->a; o->p = s->p;'),(1,'*o = *s;'),(4,'o->d = s->d; o->a = s->a; o->set(*s);'),(0,'o->d = s->d; o->a = s->a; o->b = s->b; o->c = s->c;'),(0,'Qi& d = *o; d.d = s->d; d.a = s->a; d.b = s->b; d.c = s->c;'),(3,'*o = *s;')):
 for mt in ('int','u32'):
  for it in ('u32','int'):
   for l in ('for (IT i = 0; i < k; i++) { if (i == mx) { k = i; break; } CP s++; o++; }','for (IT i = 0; i < k; i++) { if (i == mx) { k = i; break; } CQ }','IT i; for (i = 0; i < k; i++) { if (i == mx) break; CP s++; o++; } k = i;'):
    c=cp
    if 'CQ' in l:
      if cp!='*o = *s;': continue
      l=l.replace('CQ','*o++ = *s++;')
    b='u32 f(u32 x, Qi* out, MT mx) { if (x > 31) '+TW+' Sb* b = g_b + x; u32 n = fn_00b31d50(b) + 16; void* q0 = fn_00b2e4dc(n * 16, 16); Qi* s = (Qi*)q0; u32 k = fn_00b31d7c(b, (Qi*)q0, n, 0); Qi* o = out; '+l.replace('CP',c)+' fn_00b2e380(q0, n * 16); return k; }'
    b=b.replace('MT',mt).replace('IT',it)
    V.append(h.replace('struct Qi { u32 a, b, c, d; };',QS[qi])+b+'\n// as ._Z1fjP2Qi%s 00b2e890\n'%{'int':'i','u32':'j'}[mt]); N.append((qi,cp,mt,it,l[:45]))
r=tryd.score('00b2e890',V,['-O3']); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])[:1800]); open(S+'/keep/qz_00b2e890.cpp','w').write(V[i])

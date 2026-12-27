import os,bat,itertools
S=os.environ['S']; O=[];a='00a6a4e0'
H='struct M { %s };\nstruct Vf { u32 z[14]; %s; };\nextern %s Vf g_y;\n'
for m,v,k in itertools.product(['char h[24]; char d[180]; s8 n;','const char h[24]; char d[180]; const s8 n;','u32 h[6]; u32 d[45]; int n : 8;','u32 h[6]; u32 d[45]; s8 n;'],['void (*f)(int, const void*, const void*, const void*, u32, int)','void (*const f)(int, const void*, const void*, const void*, u32, int)'],['','const']):
  for q in ('M*','const M*'):
    O.append(H%(m,v,k)+'int f(int a, int b, int c, %s p) { g_y.f(a, p, p, p->d, p->n, 0); return 208; }\n// as ._Z1fiii%s %s\n'%(q,'P1M' if q=='M*' else 'PK1M',a))
r,D=bat.score(a,O); print(r)
k=min(range(len(r)),key=lambda i:r[i]); print(O[k],getattr(bat.comp,'err','')[:300]); bat.show(a,D[k],900) if r[k] else 0

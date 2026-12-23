import h4; from h4 import *
LP='for (u32 i = 0; i < o.n; i++) new (q + i) T(o.d[i]);'
LV=['for (int i = 0; i < (int)o.n; i++) new (q + i) T(o.d[i]);','for (int i = 0; i < o.n; i++) new (&q[i]) T(o.d[i]);','for (u32 i = 0; i < o.n; i++) { T* p = &q[i]; if (p) new (p) T(o.d[i]); }',
'T* p = q; for (u32 i = 0; i < o.n; i++, p++) new (p) T(o.d[i]);','T* p = q; for (u32 i = 0; i < o.n; i++) { new (p) T(o.d[i]); p++; }','for (u32 i = 0; i < o.n; i++) new (q + i) T(o[i]);','for (u32 i = 0; i < o.n; i++) new ((char*)q + i * sizeof(T)) T(o.d[i]);','for (u32 i = 0; i < o.n; ++i) new (&q[i]) T(*(o.d + i));','cc(q, o);','cs(q, o.d, o.n);']
X='static void cc(T* q, const Ar& o) { for (u32 i = 0; i < o.n; i++) new (q + i) T(o.d[i]); } static void cs(T* q, T* d, const u32& n) { for (u32 i = 0; i < n; i++) new (q + i) T(d[i]); } '
V=[]
CL='d = 0; n = 0; cap = 0;'
for l,s in F['00c60648'][:4]:
  if l not in '26': continue
  for k,lp in enumerate(LV):
    for c in ('n = 0; d = 0; cap = 0;',):
      for p in (0,1):
        t=s.replace(LP,lp).replace(CL+' } }',c+' } }').replace('void clr() {',X+'void clr() {',1)
        if p: t=t.replace('void* p) { return p; }','void* p) throw() { return p; }')
        V.append(('%sl%dp%d'%(l,k,p),t))
if __name__=='__main__':
    flags(['-O3']); go('00c60648',V,24,130)

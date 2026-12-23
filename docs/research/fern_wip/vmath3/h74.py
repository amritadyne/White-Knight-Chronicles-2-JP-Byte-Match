from h69 import *
MX='(vf4)(vu4){0,0,0,0xffffffff}'
T={}
LO={'a':'lo = vec_min(lo, X);','b':'lo = vec_min(X, lo);'}
HI={'a':'hi = vec_max(hi, X);','b':'hi = vec_max(X, hi);'}
PRE='struct B { hk_col lo, hi; };\nstatic inline void sa(hk_col& c, float f) { c.v = hk_splat(f); }\n'
for (l,lo),(h,hi) in itertools.product(LO.items(),HI.items()):
  for x in ('p[i].v','x'):
    for od in (0,1):
      for lp in ('for (int i = 1; i < n; i++) { %s }','for (int i = n - 1; i > 0; i--) { p++; %s }','p++; for (int i = 1; i < n; i++, p++) { %s }','int i = 1; while (i < n) { %s i++; }'):
        xx=x if 'p++' not in lp else x.replace('p[i]','p[0]')
        b=(' '.join((lo,hi)[::(1,-1)[od]])).replace('X',xx)
        if x=='x': b='vf4 x = '+('p[0]' if 'p++' in lp else 'p[i]')+'.v; '+b
        for j,d in enumerate(['vf4 lo = p[0].v; vf4 hi = lo;','vf4 hi = p[0].v; vf4 lo = hi;','vf4 lo = p[0].v; vf4 hi = p[0].v;','vf4 hi = p[0].v; vf4 lo = p[0].v;','vf4 lo, hi; lo = hi = p[0].v;','vf4 lo, hi; hi = lo = p[0].v;']):
          for k,e in enumerate(['o->lo.v = vec_sel(lo, VF4(0.0f), (vu4)M); o->hi.v = vec_sel(hi, VF4(0.0f), (vu4)M);','o->hi.v = vec_sel(hi, VF4(0.0f), (vu4)M); o->lo.v = vec_sel(lo, VF4(0.0f), (vu4)M);']):
            T[f'{l}{h}{x[0]}{od}{lp[:7]}{lp[16:19]}{j}{k}']=H+PRE+'void fn_00d9f370(const hk_col* p, int n, B* o) { if (n == 0) { sa(o->lo, 3.40282e+38f); sa(o->hi, -3.40282e+38f); return; } '+d+' '+lp%b+' '+e.replace('(vu4)M','(vu4)'+MX)+' }\n}\n'
print(len(T)); sv(0xd9f370,T,12)

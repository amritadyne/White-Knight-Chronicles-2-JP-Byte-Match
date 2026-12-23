from h69 import *
T={}
c=['(f->k & 3)','((f->k >> 2) & 3)','((f->k >> 4) & 3)']
for h,z1 in {'v':'o->{q}.v = VF4(0.0f);','z':'z(o->{q});','c':'o->{q} = zv();','m':'o->{q}.v = VF4(0.0f);'}.items():
 for od in ('mn','nm'):
  for eq in ('',' != 0'):
   for l,last in {'i':'if (%s) { %s }','r':'if (%s) { %s return; }','n':'if (!%s) return; %s'}.items():
    for w in ('t','r','e'):
      S_=[' '.join(z1.replace('{q}',f'{q}[{k}]') for q in od) for k in range(3)]
      if w=='e': B=f'if (f->k == 0) return; if ({c[0]}{eq}) {{ {S_[0]} }} if ({c[1]}{eq}) {{ {S_[1]} }} '+last%('('+c[2]+eq+')',S_[2])
      else: B=f'if ({c[0]}{eq}) {{ {S_[0]} }} if ({c[1]}{eq}) {{ {S_[1]} }} '+last%('('+c[2]+eq+')',S_[2]); B='if (f->k) { '+B+' }' if w=='t' else 'if (!f->k) return; '+B
      T[f'{h}{od}{eq[:2]}{l}{w}']=H+'struct K { u8 k; };\nstruct O { hk_col p[3]; hk_col m[3]; hk_col q[3]; hk_col n[3]; };\nstatic inline void z(hk_col& c) { c.v = VF4(0.0f); }\nstatic inline hk_col zv() { hk_col c; c.v = VF4(0.0f); return c; }\nvoid fn_00feb738(K* f, O* o) { '+B+' }\n}\n'
sv(0xfeb738,T)
T={}
MX='(vf4)(vu4){0,0,0,0xffffffff}'
for i,l in enumerate(['for (int i = 1; i < n; i++) { hi = vec_max(hi, p[i].v); lo = vec_min(lo, p[i].v); }','for (int i = 1; i < n; i++) { vf4 x = p[i].v; hi = vec_max(hi, x); lo = vec_min(lo, x); }','for (int i = 1; i < n; i++) { lo = vec_min(lo, p[i].v); hi = vec_max(hi, p[i].v); }']):
  for j,d in enumerate(['vf4 lo = p[0].v; vf4 hi = lo;','vf4 hi = p[0].v; vf4 lo = hi;','vf4 lo = p[0].v; vf4 hi = p[0].v;']):
    for k,e in enumerate(['o->lo.v = vec_sel(lo, VF4(0.0f), (vu4)M); o->hi.v = vec_sel(hi, VF4(0.0f), (vu4)M);','o->hi.v = vec_sel(hi, VF4(0.0f), (vu4)M); o->lo.v = vec_sel(lo, VF4(0.0f), (vu4)M);','w0(lo); w0(hi); o->lo.v = lo; o->hi.v = hi;','(&o->lo)[0].v = vec_sel(lo, VF4(0.0f), (vu4)M); (&o->lo)[1].v = vec_sel(hi, VF4(0.0f), (vu4)M);']):
      for m,s in enumerate(['o->lo.v = hk_splat(3.40282e+38f); o->hi.v = hk_splat(-3.40282e+38f);','sa(o->lo, 3.40282e+38f); sa(o->hi, -3.40282e+38f);','sa((&o->lo)[0], 3.40282e+38f); sa((&o->lo)[1], -3.40282e+38f);']):
        for g,w in enumerate(['if (n) { %s %s %s } else { %s }','if (n == 0) { %4$s } else { %1$s }']):
          if g: B='if (n == 0) { '+s+' return; } '+d+' '+l+' '+e
          else: B=w%(d,l,e,s)
          T[f'{i}{j}{k}{m}{g}']=H+'struct B { hk_col lo, hi; };\nstatic inline void w0(vf4& v) { v = vec_sel(v, VF4(0.0f), (vu4)M); }\nstatic inline void sa(hk_col& c, float f) { c.v = hk_splat(f); }\nvoid fn_00d9f370(const hk_col* p, int n, B* o) { '.replace('(vu4)M','(vu4)'+MX)+B.replace('(vu4)M','(vu4)'+MX)+' }\n}\n'
sv(0xd9f370,T)

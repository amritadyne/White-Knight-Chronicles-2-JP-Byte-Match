from rp1 import *
import re,itertools,bat
s=open(S+'/u2/last_00b585a0.cpp').read(); o='void f(T* t, int i, void* p) { Q* q = t->q; sw(q, i, p); fn_00b8313c(q->p + 104); t->h[i] = Op(0); }'; assert o in s
V=[]
for it in ('int i','u32 i','const int i','u8 i','s8 i'):
 for body in ('Q* q = t->q; sw(q, i, p); fn_00b8313c(q->p + 104); t->h[i] = Op(0);','T* t2 = t; Q* q = t->q; sw(q, i, p); fn_00b8313c(q->p + 104); t2->h[i] = Op(0);','int j = i; Q* q = t->q; sw(q, j, p); fn_00b8313c(q->p + 104); t->h[j] = Op(0);','int j = i; Q* q = t->q; sw(q, i, p); fn_00b8313c(q->p + 104); t->h[j] = Op(0);','T* t = (T*)t_c; Q* q = t->q; sw(q, i, p); fn_00b8313c(q->p + 104); t->h[i] = Op(0);','T* t = (T*)t_c; Q* q = ((T*)t_c)->q; sw(q, i, p); fn_00b8313c(q->p + 104); t->h[i] = Op(0);','Q* q = t->q; sw(q, i, p); fn_00b8313c(q->p + 104); Op* h = &t->h[i]; *h = Op(0);','Q* q = t->q; if (p) sw(q, i, p); else sw(q, i, 0); fn_00b8313c(q->p + 104); t->h[i] = Op(0);'):
  tt='volatile T* t_c' if 't_c' in body else 'T* t'
  V.append(s.replace(o,'void f(%s, %s, void* p) { %s }'%(tt,it,body)))
  V.append(s.replace(o,'void f(%s, %s, void* p) { %s }'%(tt,it,body)).replace('sw(Q* q, int i,','sw(Q* q, u8 i,'))
go('00b585a0',V)
k=open('/home/user/land/src/game/o3_00b691ec.cpp').read().replace('_00b691ec','').replace('extern "C" void stub_any();\n','')
H=k[:k.index('N* f(')]; V=[]
for nx in ('for (i = 0; i < v->n; i++) if (eq(&v->p[i]->k, k)) return i; return -1;','for (i = 0; i < v->n; i++) if (eq(&v->p[i]->k, k)) goto e; i = -1; e: return i;','u32 n = v->n; for (i = 0; i < n; i++) if (eq(&v->p[i]->k, k)) return i; return -1;','u32 n = v->n; for (i = 0; i < n; i++) if (eq(&v->p[i]->k, k)) goto e; i = -1; e: return i;','u32 n = v->n; for (i = 0; i < n; i++) if (e2(v->p[i], k)) return i; return -1;','for (i = 0; i < v->n; i++) if (e2(v->p[i], k)) return i; return -1;'):
 for rt in ('int','u32','u64'):
  for pt in ('const Ky* k','volatile Ky* k_c'):
   for a2 in ('eq(&n->k, k)','eq(k, &n->k)'):
    x=nx if '&n' not in nx else nx
    if a2=='eq(k, &n->k)': x=x.replace('eq(&v->p[i]->k, k)','eq(k, &v->p[i]->k)')
    V.append(H+'struct Vv { int z; u32 n; N** p; }; struct Oo { u32 z[4]; Vv v; };\nstatic inline bool e2(const N* n, const Ky* k) { return %s; }\nstatic inline %s fnd(Vv* v, const Ky* k) { u32 i; %s }\nu32 f(Oo* o, %s) { %sreturn fnd(&o->v, k); }\n// as ._Z1fP2OoPK2Ky 00b0af38\n'%(a2,rt,x,pt,'const Ky* k = (const Ky*)k_c; ' if '_c' in pt else ''))
r,D=bat.score('00b0af38',V,fl=['-O3']); print(sorted(r)[:10]); i=r.index(min(r)); bat.show('00b0af38',D[i],700); print(V[i][-420:]); open(S+'/u2/last_00b0af38.cpp','w').write(V[i])

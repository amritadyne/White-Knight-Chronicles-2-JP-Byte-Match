from rp1 import *
import re,itertools,bat
k=open('/home/user/land/src/game/o3_00b691ec.cpp').read().replace('_00b691ec','').replace('extern "C" void stub_any();\n','')
H=k[:k.index('N* f(')]; V=[]
for vv in ('Vv* v = &o->v;','Vv& w = o->v; Vv* v = &w;'):
 for b in ('u32 i; for (i = 0; i < v->n; i++) if (E) goto e; i = -1; e: return i;','u32 i = 0; for (; i < v->n; i++) if (E) return i; i = -1; return i;','u32 i; for (i = 0; i < v->n; i++) if (E) break; if (i == v->n) i = -1; return i;','u32 n = v->n; u32 i; for (i = 0; i < n; i++) if (E) return i; return i = -1;','u32 n = v->n; u32 i; for (i = 0; i < n; i++) if (E) goto e; i = -1; e: return i;','u32 r = -1; u32 n = v->n; for (u32 i = 0; i < n; i++) if (E) { r = i; break; } return r;','int i; for (i = 0; i < (int)v->n; i++) if (E) goto e; i = -1; e: return i;','int i; for (i = 0; (u32)i < v->n; i++) if (E) goto e; i = -1; e: return i;','u32 i; for (i = 0; i < v->n; i++) if (E) return i; return ~0u;'):
  for E in ('eq(&v->p[i]->k, k)','eq(&(*(v->p + i))->k, k)'):
   for rt in ('u32','int','void*'):
    V.append(H+'struct Vv { int z; u32 n; N** p; }; struct Oo { u32 z[4]; Vv v; };\n%s f(Oo* o, const Ky* k) { %s %s }\n// as ._Z1fP2OoPK2Ky 00b0af38\n'%(rt,vv,(b if rt!='void*' else re.sub(r'return ([^;]*);',r'return (void*)(\1);',b)).replace('E)',E+')')))
r,D=bat.score('00b0af38',V,fl=['-O3']); print(sorted(r)[:10]); i=r.index(min(r)); bat.show('00b0af38',D[i],700); print(V[i][-420:]); open(S+'/u2/last_00b0af38.cpp','w').write(V[i])
s=open(S+'/u2/last_00b585a0.cpp').read(); o='void f(T* t, int i, void* p) { Q* q = t->q; sw(q, i, p); fn_00b8313c(q->p + 104); t->h[i] = Op(0); }'; assert o in s
V=[]
TG={'u8 i':'h','s8 i':'a','u16 i':'t','volatile int i':'i','u64 i':'y','bool i':'b','const int& i':'RKi','int* ip':'Pi'}
for it in TG:
  for t2 in ('T* t','const T* t_c','volatile T* t_c'):
   for s8 in (0,1):
    v=s.replace(o,'void f(%s, %s, void* p) { %s%sQ* q = t->q; sw(q, i, p); fn_00b8313c(q->p + 104); t->h[i] = Op(0); }'%(t2,it,'T* t = (T*)t_c; ' if '_c' in t2 else '','int i = *ip; ' if 'ip' in it else '')).replace('P1TiPv','P1T%sPv'%TG[it])
    if '_c' in t2: v=v.replace('_Z1fP1T','_Z1fP%s1T'%('K' if 'const' in t2 else 'V'))
    if s8: v=v.replace('sw(Q* q, int i,','sw(Q* q, u8 i,')
    V.append(v)
go('00b585a0',V)

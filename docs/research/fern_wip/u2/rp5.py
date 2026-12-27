from rp1 import *
import re
s=open('/home/user/land/src/game/o3_00b1154c.cpp').read().replace('_00b1154c','').replace('extern "C" void stub_any();\n','')
i=s.index('extern "C" void fn('); H=s[:i].replace('struct T { int z[3]; void* nm; int y; Vc v; };','struct T { int z[3]; void* nm; u32 m_16; int w[12]; u32 m_68; Vc v; };').replace('extern char stub_d[];','extern char stub_d[]; extern char stub_e[]; extern char stub_f[];').replace('extern "C" { void* fn_00c61740','extern "C" { void* fn_00c6c998(void*, u32); void* fn_00c61740').replace('stub_00b112d0','stub_00b0fed8')
V=[]
for a2 in ('A& a = *(A*)&t->v;','A* aa = (A*)&t->v; A& a = *aa;'):
  for nn in ('n++;','n = n + 1;','int m = n + 1;'):
   for tt in ('T* t','volatile T* t_c'):
    fr='ind(n); fn_00c6b7a8(fn_00c61740(P(stub_b), t->nm)); ind(n); fn_00c6b7a8(P(stub_c)); n++; ind(M); fn_00c6b7a8(fn_00c6c998(P(stub_e), t->m_16)); ind(M); fn_00c6b7a8(fn_00c6c998(P(stub_f), t->m_68)); %s for (u32 i = 0; i < a.n; i++) stub_00b0fed8(a.d[i], M); n--; ind(n); fn_00c6b7a8(P(stub_d));'%a2
    fr=fr.replace('n++;',nn).replace('M)','m)' if 'int m' in nn else 'n)')
    if 'int m' in nn: fr=fr.replace('n--; ind(n)','ind(m - 1)')
    V.append(H+'extern "C" void f(%s, int n) { %s%s }\n// as .f 00b10204\n'%(tt,'T* t = (T*)t_c; ' if '_c' in tt else '',fr))
go('00b10204',V)
k=open('/home/user/land/src/game/o3_00b691ec.cpp').read().replace('_00b691ec','').replace('extern "C" void stub_any();\n','')
print(re.findall('struct N .*|struct Ky .*',k))
H=k[:k.index('N* f(')]; H=re.sub(r'struct N \{.*?\};','',H,flags=re.S)
V=[]
for lp in ('Vc<Nn*>& v = t->m_224; Nn** e = v.begin(); Nn** n = v.end(); while (e != n) { r = (*e++)->fd(k); if (r) break; } return r;','Nn** e = t->m_224.d; Nn** n = e + t->m_224.n; for (; e != n; e++) { r = (*e)->fd(k); if (r) break; } return r;','Vc<Nn*>& v = t->m_224; Nn** e = v.begin(); Nn** n = v.end(); for (; e != n; ++e) { r = (*e)->fd(k); if (r) return r; } return r;'):
  for a in ('Nn* r = eq(&t->k, k) ? t : 0; if (r) return r; ','Nn* r = t; if (eq(&t->k, k)) return r; r = 0; ','Nn* r = 0; if (eq(&t->k, k)) r = t; if (r) return r; ','Nn* r = eq(k, &t->k) ? t : 0; if (r) return r; ','Nn* r = t->me(k); if (r) return r; ','Nn* r = t->Nn::fd(k); if (r) return r; '):
   for ro in ('',):
    V.append(H+'template <class T> struct Vc { u32 c, n; T* d; T* begin() { return d; } T* end() { return d + n; } };\nstruct Nn { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual Nn* fd(const Ky* s); u32 z; Ky k; Nn* me(const Ky* q) { return eq(&k, q) ? this : 0; } }; inline Nn* Nn::fd(const Ky* q) { return eq(&k, q) ? this : 0; }\nstruct Tt : Nn { char y[208]; Vc<Nn*> m_224; };\nNn* f(Tt* t, const Ky* k) { %s%s }\n// as ._Z1fP2TtPK2Ky 00b69908\n'%(a,lp))
go('00b69908',V)

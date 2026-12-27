from rp1 import *
s=open('/home/user/land/src/game/o3_00b590c4.cpp').read().replace('_00b590c4','').replace('extern "C" void stub_any();\n','')
i=s.index('static inline void sw('); H=s[:i]; V=[]
for ty in ('u8','int','u32'):
  for b in ('Q* q = t->q; sw(q, i, p); fn_00b8313c(q->p + 104); t->h[i] = Op(0);','sw(t->q, i, p); fn_00b8313c(t->q->p + 104); t->h[i] = Op(0);'):
   V.append(H+'static inline void sw(Q* q, %s i, void* p) { if (p) { D* d = fn_00b63400(p); Sm s(fn_00b7798c(d->a & 159), (d->a & 32) ? 1 : 2, d); fn_00b7b0e8(q, i, &s); } else fn_00b7b0e8(q, i, 0); }\nvoid f(T* t, int i, void* p) { %s }\n// as ._Z1fP1TiPv 00b585a0\n'%(ty,b))
go('00b585a0',V)
s=open('/home/user/land/src/game/o3_00b1154c.cpp').read().replace('_00b1154c','').replace('extern "C" void stub_any();\n','')
i=s.index('extern "C" void fn_00b1154c('); H=s[:i].replace('struct T { int z[3]; void* nm; int y; Vc v; };','struct T { int z[3]; void* nm; u32 m_16; int w[12]; u32 m_68; Vc v; };').replace('extern char stub_d[];','extern char stub_d[]; extern char stub_e[]; extern char stub_f[];').replace('extern "C" { void* fn_00c61740','extern "C" { void* fn_00c6c998(void*, u32); void* fn_00c61740').replace('stub_00b112d0','stub_00b0fed8')
print(re.findall('struct T .*',H)) if 0 else None
V=[]
for fr in ('ind(n); fn_00c6b7a8(fn_00c61740(P(stub_b), t->nm)); ind(n); fn_00c6b7a8(P(stub_c)); n++; ind(n); fn_00c6b7a8(fn_00c6c998(P(stub_e), t->m_16)); ind(n); fn_00c6b7a8(fn_00c6c998(P(stub_f), t->m_68)); A& a = *(A*)&t->v; for (u32 i = 0; i < a.n; i++) stub_00b0fed8(a.d[i], n); n--; ind(n); fn_00c6b7a8(P(stub_d));',):
  for a2 in ('A& a = *(A*)&t->v;','A* aa = (A*)&t->v; A& a = *aa;'):
   for nn in ('n++;','n = n + 1;'):
    V.append(H+'extern "C" void f(T* t, int n) { %s }\n// as .f 00b10204\n'%fr.replace('A& a = *(A*)&t->v;',a2).replace('n++;',nn))
go('00b10204',V)

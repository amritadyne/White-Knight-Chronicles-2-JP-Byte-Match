exec(open(__import__('os').environ['S']+'/u2/f00.py').read())
PP='struct Pp { int a, b; }; struct Vt { int z[3]; void (*m_12)(void*, Pp); u32 (*m_16)(void*, Pp); Pp (*m_20)(void*, void*); }; extern "C" { extern Vt g_01354784_; }\n'
O=[]
for q in ('extern "C" { extern void* g_015349d0_[]; }\n','void* g_015349d0_[2] = {(void*)1};\n'):
 for d1n,d1 in sf('int','00a5a344','int'):
  d2=d1.replace('5a344','5a0d8'); d2n=d1n.replace('5a344','5a0d8')
  for b in ('Pp v = *p; int r = A(1); if (r) return r; for (;;) { if (!cl(v)) return r; r = B(1); if (r) return r; }','Pp v = *p; int r = A(1); while (r == 0 && cl(v)) r = B(1); return r;','Pp v = *p; int r = A(1); if (r) return r; while (cl(v)) { r = B(1); if (r) return r; } return r;'):
   O.append((PP+q+d1+d2+'static inline u32 cl(Pp p) { return g_01354784_.m_16(g_015349d0_[0], p); }\n',b.replace('A(',d1n+'(').replace('B(',d2n+'(')))
go('00a5a53c','int, const Pp* p','iPK2Pp',O,'int')
O=[('extern "C" { char* strcpy(char*, const char*); void* memcpy(void*, const void*, u32); }\n',b) for b in ('if (!d) return -21; memcpy(d, "200912101400", 13); return 0;','if (!d) return -21; strcpy(d, "200912101400"); return 0;','int r = -21; if (d) { memcpy(d, "200912101400", 13); r = 0; } return r;')]
go('00a5a8ac','char* d','Pc',O,'int')
VV='struct Ev { int m_0; u16 m_4; int m_8, m_12; }; struct Vv { int z[6]; void (*m_24)(Ev*, int, void*); char m_28[24]; int m_52, m_56, m_60; int y[2]; u32 m_72; };\n'
O=[]
for st in ('(v->m_72 >> 28)','(v->m_72 >> 28 & 15)'):
 for sw in ('switch (k) { case 3: case 6: break; case 4: case 5: if (%s <= 1) return; break; default: return; }'%st,'switch (k) { case 4: case 5: if (%s > 1) break; return; case 3: case 6: break; default: return; }'%st):
  for s in ('v->m_52 = b; v->m_56 = a; v->m_60 = d == 0; Ev e; e.m_0 = k; e.m_4 = d; e.m_8 = c; e.m_12 = g;','Ev e; e.m_0 = k; e.m_4 = d; e.m_8 = c; e.m_12 = g; v->m_52 = b; v->m_56 = a; v->m_60 = d == 0;','Ev e; e.m_0 = k; e.m_12 = g; e.m_8 = c; v->m_52 = b; v->m_56 = a; v->m_60 = d == 0; e.m_4 = d;'):
   O.append((VV,sw+' '+s+' v->m_24(&e, 0, v->m_28);'))
for t,m in (('int','i'),('u32','j')): go('00a5bba0','Vv* v, %s k, int a, int b, int c, int d, int g'%t,'P2Vv%siiiii'%m,O,'void')
O=[]
for t in ('void*','u32','int'):
 for q in ('extern "C" { extern Gq g_01534a64_; }\n','Gq g_01534a64_ = {{1}};\n'):
  for n,d in sf('void','00a5c778','void*'):
   for b in ('void* t = g_01354784_.m_16(G, v->m_104); if (t) { %s(t); g_01354784_.m_12(G, g_01354784_.m_20(G, t)); } v->m_104.a = 0; v->m_104.b = 0;'%n,):
    O.append(('struct Pp { int a, b; }; struct Vt { int z[3]; void (*m_12)(%s, Pp); void* (*m_16)(%s, Pp); Pp (*m_20)(%s, void*); }; extern "C" { extern Vt g_01354784_; }\nstruct Gq { int z[3]; %s m_12; }; struct Vv { int z[26]; Pp m_104; }; '%(t,t,t,t)+q+d,b.replace('G','g_01534a64_.m_12')))
go('00a5c9c4','Vv* v','P2Vv',O,'void')
for a,ch in (('00a5dabc',(('4163c',0),('4176c',4),('4163c',8),('4189c',12))),('00a5dc98',(('4163c',0),('4163c',8),('4163c',4),('4163c',12),('4176c',16),('4189c',18)))):
 O=[]
 for r in ('int','u32'):
  C=['fn_00a%s(h, o + %d)'%(n,k) for n,k in ch]
  h='extern "C" { '+' '.join('%s fn_00a%s(void*, char*);'%(r,n) for n in ('4163c','4176c','4189c'))+' }\n'
  O+=[(h,' '.join('if (!%s) return -21;'%c for c in C)+' return 0;'),(h,'if ('+' && '.join(C)+') return 0; return -21;'),(h,'if ('+' || '.join('!'+c for c in C)+') return -21; return 0;'),(h,' '.join('if (!%s) return -21;'%c for c in C[:-1])+' return %s ? 0 : -21;'%C[-1])]
 go(a,'void* h, char* o','PvPc',O,'int')
PC='static inline u32 pc(u32 x) { x = (x & 0x55555555) + ((x >> 1) & 0x55555555); x = (x & 0x33333333) + ((x >> 2) & 0x33333333); x = (x & 0x0f0f0f0f) + ((x >> 4) & 0x0f0f0f0f); x = (x & 0x00ff00ff) + ((x >> 8) & 0x00ff00ff); return (x & 0xffff) + (x >> 16); }\n'
B8='struct De { u16 b, c; int a; }; struct Bb { int z; u32 m_4; int y; De m_12[1]; };\n'
O=[(PC+B8,'int n = pc(b->m_4 & (0xffffffffu >> (31 - i))) - 1; '+c+' '+r) for c in ('if (n < 0) n = 0;','n = n < 0 ? 0 : n;','n = n > 0 ? n : 0;') for r in ('if (b->m_12[n].b == i) return (u16)n; return 0xffff;','return b->m_12[n].b == i ? (u16)n : 0xffff;','int r = 0xffff; if (b->m_12[n].b == i) r = (u16)n; return r;')]
for t,m in (('int','i'),('u32','j')): go('00a5df68','const Bb* b, %s i'%t,'PK2Bb'+m,O,'int')
O=[('struct K7 { int a[7]; }; struct Kk { K7 a, b; u8 m_56; };\nextern "C" { void fn_00bc80a0(void*, int, u32); void fn_00a41a38(void*, const char*, const char*, int); }\n',b) for b in ('if (!k || n < 92) return -21; fn_00bc80a0(k, 0, 92); fn_00a41a38(k, (char*)k + 92, (char*)k + n, 1); k->a.a[3] += 92; k->b = k->a; k->m_56 = 1; return 0;','if (!k || n < 92) return -21; fn_00bc80a0(k, 0, 92); fn_00a41a38(k, (char*)k + 92, (char*)k + n, 1); k->m_56 = 1; k->a.a[3] += 92; k->b = k->a; return 0;')]
go('00a5ec70','Kk* k, u32 n','P2Kkj',O,'int')
O=[('struct Rt { int i; void* p; }; struct Ll { int z[2]; u32 m_8; }; extern "C" { extern const Rt g_011bcfec_; }\n'+stub('void**','stub_00a612f0','const Ll*, int'),b) for b in ('if (l) { u32 n = l->m_8; for (u32 k = i; k < n; k++) { void** e = stub_00a612f0(l, k); if (e && *e) { Rt r; r.p = *e; r.i = k; return r; } } } return g_011bcfec_;','if (l) { u32 n = l->m_8; for (u32 k = i; k < n; k++) { void** e = stub_00a612f0(l, k); if (e && *e) { Rt r; r.i = k; r.p = *e; return r; } } } return g_011bcfec_;')]
go('00a614b8','const Ll* l, u32 i','PK2Llj',O,'Rt')
# fixes
O=[]
for gd in GD('Gs','g_01531688_'):
 for kd in ('struct K8 { u32 a, b; } __attribute__((aligned(8)));','struct K8 { u64 v; };'):
  for call,ex in (('fn_00a3ce74(e->m_4, k)',''),('eq(e->m_4, k)','static inline int eq(const Pr& a, const K8& b) { return fn_00a3ce74(a, b); }\n'),('fn_00a3ce74(e->m_4, *q)','')):
   for l in ('for (int i = 0; i < 256; i++) { E32* e = &g.m_1932[i]; IF }','for (E32* e = g.m_1932; e != g.m_1932 + 256; e++) { IF }'):
    c='if (CALL && e->m_0 == 2 && (u16)(id ^ e->m_12) == 0) { fn_00a43fc8(&e->m_16, &e->m_24); e->m_0 = 3; return; }'.replace('CALL',call)
    O.append(('struct Pr { u32 a, b; }; '+kd+' struct E32 { u8 m_0; Pr m_4; u32 m_12; Pr m_16, m_24; }; struct Gs { char z[1932]; E32 m_1932[256]; }; '+gd+'extern "C" { int fn_00a3ce2c(K8); int fn_00a3ce74(Pr, K8); void fn_00a43fc8(Pr*, Pr*); }\n'+ex,(('const K8* q = &k; ' if '*q' in call else '')+'if (fn_00a3ce2c(k)) return; '+l.replace('IF',c)).replace('g.','g_01531688_.')))
go('00a331e0','K8 k, u32 id','2K8j',O,'void')
O=[('struct Qx { char z[1100]; void* m_1100; }; struct Ft { int z[42]; void (*m_168)(void*, const char*, const char*, u16); }; '+gd+'extern "C" void fn_00a401d8(const void*, u16*);\n'+'static inline u16 rd(const void* p) { u16 n = 0; fn_00a401d8(p, &n); return n; }\n',b.replace('G','g_01531664_')) for gd in GD('Ft*','g_01531664_','{(Ft*)1}') for b in ('u16 n = rd(b); u16 r = n + 2; if (q && q->m_1100 && G) G->m_168(q->m_1100, a + 1, b + 2, n); return r;','u16 n = rd(b); if (!q) return (u16)(n + 2); if (!q->m_1100) return (u16)(n + 2); if (G) G->m_168(q->m_1100, a + 1, b + 2, n); return (u16)(n + 2);','u16 n = 0; fn_00a401d8(b, &n); int k = n; u16 r = k + 2; if (q && q->m_1100 && G) { G->m_168(q->m_1100, a + 1, b + 2, k); } return r;','int n = rd(b); u16 r = n + 2; if (q && q->m_1100 && G) G->m_168(q->m_1100, a + 1, b + 2, n); return r;')]
go('00a388ac','Qx* q, int, const char* a, const char* b','P2QxiPKcS2_',O,'int')

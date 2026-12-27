exec(open(__import__('os').environ['S']+'/u2/f00.py').read())
O=[(E+'struct Q8 { u32 a, b; };\nextern "C" { u32 fn_00a2d648(u32, int*, %s*, u16*, u16*); u32 fn_00a33464(%s, u32); }\n'%(t,t),'u32 e = g1(); if (e) return e; u16 x, y; int p; %s q; u32 r = fn_00a2d648(a, &p, &q, &x, &y); if (r == 0) r = fn_00a33464(q, b); u32 k = g2(); return k ? k : r;'%t) for t in ('u64','Q8')]
go('00a2c424','u32 a, u32 b','jj',O,'u32')
O=[('struct Qx { char z[1100]; void* m_1100; }; struct Ft { int z[42]; void (*m_168)(void*, const char*, const char*, %s); }; '%at+gd+'extern "C" void fn_00a401d8(const void*, u16*);\n',b.replace('G','g_01531664_')) for at in ('u16','u32') for gd in GD('Ft*','g_01531664_','{(Ft*)1}') for b in ('u16 n = 0; fn_00a401d8(b, &n); u32 r = n + 2; if (q && q->m_1100 && G) G->m_168(q->m_1100, a + 1, b + 2, n); return (u16)r;','u16 n = 0; fn_00a401d8(b, &n); u16 k = n; u32 r = k + 2; if (q && q->m_1100 && G) G->m_168(q->m_1100, a + 1, b + 2, k); return (u16)r;','u16 n = 0; fn_00a401d8(b, &n); if (q && q->m_1100 && G) { u16 k = n; G->m_168(q->m_1100, a + 1, b + 2, k); return (u16)(k + 2); } return (u16)(n + 2);','u16 n = 0; fn_00a401d8(b, &n); u32 k = n; u32 r = k + 2; if (q && q->m_1100 && G) G->m_168(q->m_1100, a + 1, b + 2, k); return (u16)r;')]
for r in ('int','u16'): go('00a388ac','Qx* q, int, const char* a, const char* b','P2QxiPKcS2_',O,r)
O=[]
GS2=GS.replace('void (*m_1664)(E16*)','void (*m_1664)(E16*)')
for gd in GD('Gs','g_01531688_'):
 for ty,x in (('Pr','s->m_0[i]'),('u64','((u64)s->m_0[i].a << 32) | s->m_0[i].b'),('u64','((u64)s->m_0[i].a << 32) + s->m_0[i].b'),('u64','mk(&s->m_0[i])'),('u64','mk2(s->m_0[i])'),('Pr','s->m_0[i]')):
   O.append((GS+'struct Cx { Pr m_0[16]; u32 m_128, m_132; };\nstatic inline u64 mk(const Pr* p) { return ((u64)p->a << 32) | p->b; }\nstatic inline u64 mk2(Pr p) { return ((u64)p.a << 32) | p.b; }\n'+gd+EX%ty,('fn_00bc80a0(g.m_1408, 0, 256); for (int i = 0; i < 16; i++) fn_00a3cf08(&g.m_1668[i], X); g.m_1924 = s->m_128; g.m_1928 = fn_00a2e6f8(s->m_132); g.m_1664(g.m_1668); g.m_1664 = 0;').replace('X',x).replace('g.','g_01531688_.')))
go('00a3224c','const Cx* s','PK2Cx',O,'void')
O=[]
for gd in GD('Gs','g_01531688_'):
  for a1,a2 in (('u64','((u64)e->m_4.a << 32) | e->m_4.b'),('Pr','e->m_4')):
   for l in ('for (int i = 0; i < 256; i++) { E32* e = &g.m_1932[i]; IF }','for (E32* e = g.m_1932; e != g.m_1932 + 256; e++) { IF }','E32* e = g.m_1932; for (int i = 0; i < 256; i++, e++) { IF }'):
    for c in ('if (fn_00a3ce74(ARG, k) && e->m_0 == 2 && (u16)(id ^ e->m_12) == 0) { fn_00a43fc8(&e->m_16, &e->m_24); e->m_0 = 3; return; }','if (fn_00a3ce74(ARG, k) && e->m_0 == 2 && (u16)id == (u16)e->m_12) { fn_00a43fc8(&e->m_16, &e->m_24); e->m_0 = 3; return; }'):
     O.append(('struct Pr { u32 a, b; }; struct K8 { u64 v; }; struct E32 { u8 m_0; Pr m_4; u32 m_12; Pr m_16, m_24; }; struct Gs { char z[1932]; E32 m_1932[256]; }; '+gd+'extern "C" { int fn_00a3ce2c(K8); int fn_00a3ce74(%s, K8); void fn_00a43fc8(Pr*, Pr*); }\n'%a1,('if (fn_00a3ce2c(k)) return; '+l.replace('IF',c)).replace('ARG',a2).replace('g.','g_01531688_.')))
go('00a331e0','K8 k, u32 id','2K8j',O,'void')
E2='extern "C" u32 fn_00a2e6f8(u32);\nstatic inline u32 ck(u32 x) { return fn_00a2e6f8(x); }\n'
import random
random.seed(5)
for a,o,ft,ev,fs in (('00a394b4','struct O3 { int x, y, z; };','struct Ft { int z[37]; u32 (*m_f)(void*, u16, O3*); };','struct Ev { int m_0; u32 m_4; int m_8, m_12, m_16, m_20, m_24; }; struct Gg { int m_0; int z[13]; int m_56; void (*m_f)(Ev*); };',['v.m_0 = g.m_0;','v.m_4 = id;','v.m_8 = o.z;','v.m_12 = o.x;','v.m_16 = o.z;','v.m_20 = 0;','v.m_24 = g.m_56;']),('00a39580','struct O3 { u16 a, b; };','struct Ft { int z[36]; u32 (*m_f)(void*, u16, O3*); };','struct Ev { int m_0; u32 m_4; int m_8, m_12, m_16, m_20; }; struct Gg { int m_0; int z[16]; void (*m_f)(Ev*); int m_72; };',['v.m_0 = g.m_0;','v.m_4 = id;','v.m_8 = o.a;','v.m_12 = o.b;','v.m_16 = 0;','v.m_20 = g.m_72;'])):
 O=[]
 for k in range(60):
  f=fs[:]
  if k: random.shuffle(f)
  for z in ('0','r'):
   O.append((E2+o+ft+ev+'\n'+GD('Gg','g_01533e18_')[k%2]+GD('Ft*','g_01531664_','{(Ft*)1}')[0],('O3 o; Ev v; u32 r = ck(g_01531664_->m_f(a, id, &o)); if (r) return r; %s g.m_f(&v); return 0;'%' '.join(f).replace(' = 0;',' = %s;'%z)).replace('g.','g_01533e18_.')))
 go(a,'void* a, u16 id','Pvt',O,'u32')
O=[('struct Ht; struct Pq { char z[1028]; %s m_1028; int y[2]; Ht* m_1040; char x[24]; u32 m_1068; char w[56]; int m_1128; };\nextern "C" { int fn_00a44a94(u32); int fn_00a46218(u32, %s, Ht*); int fn_00a460f0(u32, Ht*); }\n'%(t,t)+stub('u32','stub_00a3ba78','Pq*, u32, int'),'if (!p) return 3; if (p->m_1128 && (p->m_1068 & 1) && fn_00a44a94(h)) { if (fn_00a46218(h, p->m_1028, p->m_1040) == 1 || fn_00a460f0(h, p->m_1040) == 1) return stub_00a3ba78(p, h, 3); } return 1000;') for t in ('u32','void*')]
go('00a3bc20','Pq* p, u32 h','P2Pqj',O,'u32')
for a,i,cb in (('00a3f5d8',2,'00a3f560'),('00a3f73c',0,'00a3f6c4')):
 O=[]
 for gd in GD('Fp','g_0157f5d8_[2]','{{1}}')[:1]:
  for mt in ('int','u32'):
   for s in ('m += 4; d.m_168 = k + m;','d.m_168 = &k[m + 4];','d.m_168 = (const u8*)((u32)k + (m + 4));','d.m_168 = (const u8*)((m + 4) + (u32)k);','int j = m + 4; d.m_168 = k + j;','d.m_168 = sk(k, m + 4);','d.m_168 = sk2(k, m);'):
    O.append(('struct Cc { int a[7]; }; struct Kd { int a[42]; const u8* m_168; void* m_172; }; struct Fp { void (*f)(Kd*); void* a; }; static inline const u8* sk(const u8* p, int n) { return p + n; }\nstatic inline const u8* sk2(const u8* p, int n) { n += 4; return p + n; }\n'+gd+'extern "C" { int fn_00a402dc(const u8*, u32*); void fn_00a41a38(Cc*, const u8*, const u8*, int); void fn_00a419b0(Cc*, %s*); }\n'%mt+stub('void','stub_'+cb,'Cc*, Kd*'),'u32 n; %s m; Cc c; Kd d;'%mt+' fn_00a402dc(k, &n); if (g_0157f5d8_[%d].f) { fn_00a41a38(&c, k + 4, k + 180, 2); stub_%s(&c, &d); fn_00a419b0(&c, &m); %s d.m_172 = g_0157f5d8_[%d].a; g_0157f5d8_[%d].f(&d); } return n;'%(i//2,cb,s,i//2,i//2)))
 go(a,'int, int, int, const u8* k','iiiPKh',O,'int')
O=[(SY+MT,'if (!m || m->m_0 != 1 || !m->m_16 || !o) return 2; *o = 0; int r = sy1(103, *m->m_16); '+x) for x in ('u32 e = 0; if (r == 0) *o = 1; else e = r != (int)0x8001000a ? 900 : 0; return e;','if (r == 0) { *o = 1; return 0; } return r != (int)0x8001000a ? 900 : 0;','if (r) return r != (int)0x8001000a ? 900 : 0; *o = 1; return 0;','if (r) { if (r != (int)0x8001000a) return 900; } else *o = 1; return 0;','if (r == 0) *o = 1; else if (r != (int)0x8001000a) return 900; return 0;')]
go('00a40e04','Mt* m, u8* o','P2MtPh',O,'u32')

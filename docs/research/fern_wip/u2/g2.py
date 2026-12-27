exec(open(__import__('os').environ['S']+'/u2/f00.py').read())
E='extern "C" u32 fn_00a2e6f8(u32);\n'
O=[(E+'struct En { u32 (*f)(void*, u16, void*); void* a; }; struct Gg { char z[1100]; void* m_1100; }; '+gd,b.replace('G','g_01533e18_')) for gd in GD('Gg*','g_01533e18_','{(Gg*)1}') for b in ('u32 r = 0; for (int i = 0; i < n; i++) { r = fn_00a2e6f8(e[i].f(G->m_1100, id, e[i].a)); if (r) break; } return r;','u32 r = 0; for (int i = 0; i < n; i++) { r = fn_00a2e6f8(e[i].f(G->m_1100, id, e[i].a)); if (r) return r; } return r;','u32 r = 0; for (int i = 0; i < n && r == 0; i++) r = fn_00a2e6f8(e[i].f(G->m_1100, id, e[i].a)); return r;')]
go('00a393e4','const En* e, int n, u16 id','PK2Enit',O,'u32')
for a,o,ft,ev in (('00a394b4','struct O3 { int x, y, z; };','struct Ft { int z[37]; u32 (*m_f)(void*, u16, O3*); };',('struct Ev { int m_0; u32 m_4; int m_8, m_12, m_16, m_20, m_24; }; struct Gg { int m_0; int z[13]; int m_56; void (*m_f)(Ev*); };',['v.m_0 = g.m_0; v.m_4 = id; v.m_8 = o.z; v.m_12 = o.x; v.m_16 = o.z; v.m_20 = 0; v.m_24 = g.m_56;'])),('00a39580','struct O3 { u16 a, b; };','struct Ft { int z[36]; u32 (*m_f)(void*, u16, O3*); };',('struct Ev { int m_0; u32 m_4; int m_8, m_12, m_16, m_20; }; struct Gg { int m_0; int z[16]; void (*m_f)(Ev*); int m_72; };',['v.m_0 = g.m_0; v.m_4 = id; v.m_8 = o.a; v.m_12 = o.b; v.m_16 = 0; v.m_20 = g.m_72;']))):
 O=[]
 for gd in GD('Gg','g_01533e18_'):
  for gp in GD('Ft*','g_01531664_','{(Ft*)1}'):
   for d in ('O3 o; Ev v;','Ev v; O3 o;'):
    for s in ev[1]:
     for sh in ('u32 r = fn_00a2e6f8(g_01531664_->m_f(a, id, &o)); if (r) return r; %s g.m_f(&v); return 0;'%s,'u32 r = fn_00a2e6f8(g_01531664_->m_f(a, id, &o)); if (r == 0) { %s g.m_f(&v); r = 0; } return r;'%s):
      O.append((E+o+ft+ev[0]+'\n'+gd+gp,(d+' '+sh).replace('g.','g_01533e18_.')))
 go(a,'void* a, u16 id','Pvt',O,'u32')
O=[]
for ab in ('int','u32','bool'):
 for b in ('if (!p) return 3; if (p->m_1128 && (p->m_1068 & 1) && fn_00a44a94(h)) { if (fn_00a46218(h, p->m_1028, p->m_1040) == 1 || fn_00a460f0(h, p->m_1040) == 1) return stub_00a3ba78(p, h, 3); } return 1000;','if (!p) return 3; if (!p->m_1128 || !(p->m_1068 & 1) || !fn_00a44a94(h)) return 1000; if (fn_00a46218(h, p->m_1028, p->m_1040) != 1 && fn_00a460f0(h, p->m_1040) != 1) return 1000; return stub_00a3ba78(p, h, 3);'):
  O.append(('struct Ht; struct Pq { char z[1028]; int m_1028; int y[2]; Ht* m_1040; char x[24]; u32 m_1068; char w[56]; int m_1128; };\nextern "C" { int fn_00a44a94(u32); int fn_00a46218(u32, int, Ht*); int fn_00a460f0(u32, Ht*); }\n'+stub('u32','stub_00a3ba78','Pq*, u32, int'),b))
go('00a3bc20','Pq* p, u32 h','P2Pqj',O,'u32')
for a,i,cb in (('00a3f5d8',2,'00a3f560'),('00a3f73c',0,'00a3f6c4')):
 O=[]
 for gd in GD('Fp','g_0157f5d8_[2]','{{1}}'):
  gd=gd.replace('const ','')
  for d in ('u32 n; int m; Cc c; Kd d;','int m; u32 n; Cc c; Kd d;','Kd d; Cc c; int m; u32 n;'):
   for s in ('d.m_168 = k + 4 + m; d.m_172 = g_0157f5d8_[%d].a; g_0157f5d8_[%d].f(&d);'%(i//2,i//2),'d.m_168 = k + (m + 4); d.m_172 = g_0157f5d8_[%d].a; g_0157f5d8_[%d].f(&d);'%(i//2,i//2)):
    O.append(('struct Cc { int a[7]; }; struct Kd { int a[42]; const u8* m_168; void* m_172; }; struct Fp { void (*f)(Kd*); void* a; }; '+gd+'extern "C" { void fn_00a402dc(const u8*, u32*); void fn_00a41a38(Cc*, const u8*, const u8*, int); void fn_00a419b0(Cc*, int*); }\n'+stub('void','stub_'+cb,'Cc*, Kd*'),d+' fn_00a402dc(k, &n); if (g_0157f5d8_[%d].f) { fn_00a41a38(&c, k + 4, k + 180, 2); stub_%s(&c, &d); fn_00a419b0(&c, &m); %s } return n;'%(i//2,cb,s)))
 go(a,'int, int, int, const u8* k','iiiPKh',O,'int')
MT='struct Mt { u8 m_0; int m_4; u32 m_8; int m_12; u32* m_16; };\n'
O=[(MT+stub('u32','stub_00a40f50','u32*')+stub('u32','stub_00a40d94','Mt*'),b) for b in ('if (!m || m->m_0 != 1) return 2; u32 me; u32 r = stub_00a40f50(&me); if (r) return r; if (m->m_4 && m->m_8 == me) m->m_4++; else { r = stub_00a40d94(m); if (r) return r; r = stub_00a40f50(&m->m_8); if (r) return r; m->m_4++; } if (o) *o = m->m_4; return r;','if (!m || m->m_0 != 1) return 2; u32 me; u32 r = stub_00a40f50(&me); if (r) return r; if (m->m_4 && m->m_8 == me) m->m_4++; else { u32 e = stub_00a40d94(m); if (e) return e; e = stub_00a40f50(&m->m_8); if (e) return e; m->m_4++; } if (o) *o = m->m_4; return r;')]
go('00a40bac','Mt* m, int* o','P2MtPi',O,'u32')
O=[(SY+MT,b) for b in ('if (!m || m->m_0 != 1 || !m->m_16 || !o) return 2; *o = 0; int r = sy1(103, *m->m_16); if (r == 0) { *o = 1; return 0; } return r == (int)0x8001000a ? 0 : 900;','if (!m || m->m_0 != 1 || !m->m_16 || !o) return 2; *o = 0; int r = sy1(103, *m->m_16); if (r == 0) { *o = m->m_0; return 0; } if (r == (int)0x8001000a) return 0; return 900;','if (!m || m->m_0 != 1 || !m->m_16 || !o) return 2; *o = 0; int r = sy1(103, *m->m_16); if (r == (int)0x8001000a) return 0; if (r) return 900; *o = 1; return 0;')]
go('00a40e04','Mt* m, u8* o','P2MtPh',O,'u32')
O=[(SY+MT+'struct At { u32 a, b, c, d; u64 e; int f; int g; char n[8]; };\nextern "C" int fn_00a40024(u32**, int);\n',b.replace('INIT',i)) for i in ('At a; a.a = 2; a.b = 32; a.c = 512; a.d = 8192; a.e = 0; a.f = 0; a.n[0] = 0;','At a; a.c = 512; a.d = 8192; a.a = 2; a.b = 32; a.e = 0; a.f = 0; a.n[0] = 0;','At a; a.a = 2; a.b = 32; a.c = 512; a.d = 8192; a.f = 0; a.e = 0; a.n[0] = 0;') for b in ('if (!m) return 2; m->m_16 = 0; if (fn_00a40024(&m->m_16, 4)) return 100; INIT return (int)sy2(100, (u32)m->m_16, (u32)&a) ? 900 : 0;','if (!m) return 2; m->m_16 = 0; if (fn_00a40024(&m->m_16, 4)) return 100; INIT int r = sy2(100, (u32)m->m_16, (u32)&a); if (r) return 900; return 0;')]
go('00a41030','Mt* m','P2Mt',O,'u32')
O=[(TB+'extern "C" { int fn_00a3fc2c(En**); int fn_00a40024(En**, u32); }\n',b) for b in ('if (!t || n > 0xffff) return 2; t->m_4 = (n & ~15) + 16; if (t->m_4 > 0xffff) t->m_4 = 0xffff; fn_00a3fc2c(&t->m_8); if (fn_00a40024(&t->m_8, t->m_4 * 4)) return 100; for (u32 i = 0; i < t->m_4; i++) t->m_8[i].a = 0xffff; return 0;','if (!t || n > 0xffff) return 2; t->m_4 = (n & ~15) + 16; if (t->m_4 > 0xffff) t->m_4 = 0xffff; fn_00a3fc2c(&t->m_8); if (fn_00a40024(&t->m_8, t->m_4 * 4)) return 100; u32 k = t->m_4; for (u32 i = 0; i < k; i++) t->m_8[i].a = 0xffff; return 0;','if (!t || n > 0xffff) return 2; t->m_4 = (n & ~15) + 16; if (t->m_4 > 0xffff) t->m_4 = 0xffff; fn_00a3fc2c(&t->m_8); if (fn_00a40024(&t->m_8, t->m_4 * 4)) return 100; En* e = t->m_8; u32 k = t->m_4; for (u32 i = 0; i < k; i++) e[i].a = 0xffff; return 0;')]
O+=[(h+'// ',b.replace('.a = 0xffff','.a = (u16)-1')) for h,b in O]
go('00a44f68','u32 n, Tb* t','jP2Tb',[(h.replace('// ',''),b) for h,b in O],'u32')
O=[(TB+stub('void','stub_00a44ec0','u32, Tb*'),b) for b in ('if (!t) stub_00a4516c(&t); if (c != 0xffff && t->m_0 && t->m_4) { for (u32 i = 0; i < t->m_4; i++) if (t->m_8[i].a == c) stub_00a44ec0(i, t); }','if (!t) stub_00a4516c(&t); if (c == 0xffff) return; if (!t->m_0) return; for (u32 i = 0; i < t->m_4; i++) { if (t->m_8[i].a == c) stub_00a44ec0(i, t); }')]
go('00a45f1c','int c, Tb* t','iP2Tb',O,'void'); go('00a45f1c','u32 c, Tb* t','jP2Tb',O,'void')
O=[(TB+stub('int','stub_00a44f68','u32, Tb*')+stub('int','stub_00a45044','u32, Tb*'),b) for b in ('if (!t) stub_00a4516c(&t); if (t->m_4 == 0) { if (stub_00a44f68(i, t)) return; } else if (t->m_4 <= i) { if (stub_00a45044(i, t)) return; } if (t->m_8[i].a == 0xffff) t->m_8[i].b = 1;','if (!t) stub_00a4516c(&t); if (t->m_4) { if (t->m_4 <= i && stub_00a45044(i, t)) return; } else if (stub_00a44f68(i, t)) return; if (t->m_8[i].a == 0xffff) t->m_8[i].b = 1;')]
go('00a45ff8','u32 i, Tb* t','jP2Tb',O,'void')
H=stub('u32','stub_00a4a400','')+stub('void','stub_00a4a448','')+stub('Cn*','stub_00a4957c','u32')+'extern "C" void fn_00a401b4(u8*, u16);\n'
O=[(CN%u+H,b) for u in ('u16','u32') for b in ('u32 e = stub_00a4a400(); if (e) return e; u32 r = 2; Cn* c = stub_00a4957c(h); if (c) { u8 b[3]; b[0] = w; fn_00a401b4(b + 1, v); r = c->m_144(c->m_120, 39, 0xffff, b, 3, 64); } stub_00a4a448(); return r;',)]
for sg,m in (('u32 h, u16 v, u8 w','jth'),('u32 h, u32 v, u8 w','jjh'),('u32 h, u32 v, u32 w','jjj')): go('00a4a958',sg,m,O,'u32')

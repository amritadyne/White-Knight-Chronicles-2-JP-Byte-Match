exec(open(__import__('os').environ['S']+'/u2/f00.py').read())
U=lambda n,a: stub('u32','stub_'+n,a)
IN=stub('int','stub_00a3ca28','Dv*'); D1=stub('void','stub_00a3d0cc','int, int, int'); D0=stub('void','stub_00a3d0cc','u32, u32, int')
C70=stub('u32','stub_00a3ca70','Dv*, int*')
O=[]; O2=[]
for sd in ('struct Sa { u8 a[8]; };','struct Sa { u16 f, p; u32 ad; };','struct Sa { u8 l, f; u16 p; u32 ad; };','struct Sa { u8 a[4]; u32 b; };'):
 F2=sd+'struct Fz { int z[2]; u32 (*m_8)(int*, Sa, void*, u32, int*); int zz[2]; u32 (*m_20)(int, Sa, void*, void*, void*, int*); int y[15]; u32 (*m_84)(Sa); }; extern "C" { extern Fz* g_0153165c_; }\n'
 for b in ('u32 r = 2; u32 q = g_0153165c_->m_84(k); if (q) return r; *o = q; if (!b || !stub_00a3ca28(d)) return r; r = 50005; if (d->m_12 == 1) { r = g_0153165c_->m_20(d->m_8, k, a, b, c, o); if (r == 0) stub_00a3d0cc(*o, 0, 28); } return r;','if (g_0153165c_->m_84(k)) return 2; *o = 0; if (!b || !stub_00a3ca28(d)) return 2; if (d->m_12 != 1) return 50005; u32 r = g_0153165c_->m_20(d->m_8, k, a, b, c, o); if (r == 0) stub_00a3d0cc(*o, 0, 28); return r;'): O.append((DV+F2+IN+D1,b))
 for w in ('if (w) t->m_12 = *w; else stub_00a3d000(&t->m_12);',):
   O2.append((F2+'struct Ws { int a, b, c, d; }; struct Tm { int m_0, m_4, m_8; Ws m_12; void* m_28; int m_32; };\n'+stub('Tm*','stub_00a3e058','')+stub('void','stub_00a3d000','Ws*')+stub('void','stub_00a3de38','Tm*'),'*h = 0; Tm* t = stub_00a3e058(); u32 r = 3; if (t) { %s t->m_28 = a; r = g_0153165c_->m_8(&t->m_8, v, &t->m_28, 3, &t->m_32); if (r) stub_00a3de38(t); else { *h = t; t->m_4 = 1; } } return r;'%w))
   O2.append((O2[-1][0],'*h = 0; Tm* t = stub_00a3e058(); if (!t) return 3; %s t->m_28 = a; u32 r = g_0153165c_->m_8(&t->m_8, v, &t->m_28, 3, &t->m_32); if (r) { stub_00a3de38(t); return r; } *h = t; t->m_4 = 1; return r;'%w))
go('00a3da6c','Dv* d, Sa k, void* a, void* b, void* c, int* o','P2Dv2SaPvS1_S1_Pi',O,'u32',500)
go('00a3e0ac','Tm** h, Sa v, void* a, const Ws* w','PP2Tm2SaPvPK2Ws',O2,'u32',500)
QQ='struct Qq { u32 m_0, m_4, m_8, m_12, m_16; int m_20, m_24; };\nextern "C" %s fn_00bc8580(void*, const void*, u32);\n'
B='if (!p || !q || !n) return 2; A u32 r = stub_00a3be08(q, &a); if (r) return r; if (n > a) return 200; u32 e = stub_00a3be30(q, &k); if (e) return e; if (n <= k) { M(p, (void*)(q->m_16 + q->m_0), n); return r; } M(p, (void*)(q->m_16 + q->m_0), k); M((char*)p + k, (void*)q->m_16, n - k); return r;'.replace('M(','fn_00bc8580(')
go('00a3c0fc','void* p, Qq* q, u32 n','PvP2Qqj',[(QQ%'void*'+U('00a3be08','Qq*, u32*')+U('00a3be30','Qq*, u32*'),B.replace('A ',x)) for x in ('u32 k = 0, a = 0; ','u32 a, k; a = k = 0; ','u32 a, k; k = a = 0; ','u32 k, a; k = a = 0; ','u32 k, a; a = k = 0; ','u32 k, a; a = 0; k = 0; ','u32 a, k; k = 0; a = 0; ')],'u32')
B='if (!q || !p || !n) return 2; u32 a = 0; u32 r = stub_00a3be90(q, &a); if (r) return r; if (n > a) return 200; u32 k = q->m_8 - q->m_4; if (n <= k) { M((void*)(q->m_4 + q->m_16), p, n); X return r; } M((void*)(q->m_4 + q->m_16), p, k); q->m_12 += k; n -= k; M((void*)q->m_16, (char*)p + k, n); q->m_4 = n; q->m_12 += n; return r;'.replace('M(','fn_00bc8580(')
go('00a3c25c','Qq* q, void* p, u32 n','P2QqPvj',[(QQ%'void*'+U('00a3be90','Qq*, u32*'),B.replace('X ',x)) for x in ('q->m_4 += n; q->m_12 += n; if (q->m_8 == q->m_4) q->m_4 = 0; ','q->m_12 += n; q->m_4 += n; if (q->m_8 == q->m_4) q->m_4 = 0; ')],'u32')
K='struct Cn { char z[1068]; u32 m_1068; char x[20]; int m_1092; void* m_1096; void* m_1100; char w[136]; void (*m_1240)(void*); int m_1244; };\n'
O=[(K+'struct F1 { int z[22]; u32 (*m_88)(void*, void*); u32 (*m_92)(void*, void*); }; struct F2 { int z[9]; u32 (*m_36)(void*, void*); }; extern "C" { extern F1* g_01531654_; extern F2* g_01531664_; u32 fn_00a2e6f8(u32); }\n',b) for b in ('if (c->m_1092 == 2) return fn_00a2e6f8(g_01531664_->m_36(c->m_1100, a)); u32 r = fn_00a2e6f8(g_01531654_->m_88(c->m_1096, a)); if (r) return r; return fn_00a2e6f8(g_01531654_->m_92(c->m_1096, b));','if (c->m_1092 != 2) { u32 r = fn_00a2e6f8(g_01531654_->m_88(c->m_1096, a)); if (r) return r; return fn_00a2e6f8(g_01531654_->m_92(c->m_1096, b)); } return fn_00a2e6f8(g_01531664_->m_36(c->m_1100, a));')]
go('00a2f358','Cn* c, void* a, void* b','P2CnPvS1_',O,'u32')
O=[]
for od in ('v.p = c; v.id = id; v.x = c->m_1244;','v.x = c->m_1244; v.id = id; v.p = c;'):
 for z in ('E3 v = { 0 };','E3 v; memset(&v, 0, 12);','E3 v = { 0, 0, 0 };'):
  O.append((K+'struct E3 { void* p; u32 id; int x; }; struct F3 { int z[14]; int (*m_56)(void*); int y[4]; void (*m_76)(void*, u16); }; extern "C" { extern F3* g_01531658_; void* memset(void*, int, u32); }\n','if (!c) return; if (c->m_1092 != 2) { if (g_01531658_ && g_01531658_->m_56(c)) g_01531658_->m_76(c, id); return; } %s c->m_1068 &= ~1; if (c->m_1240) { %s c->m_1240(&v); }'%(z,od)))
go('00a30804','u16 id, Cn* c','tP2Cn',O,'void')
O=[]
for od in ('v.p = c; v.id = id; v.x = c->m_1244;','v.x = c->m_1244; v.id = id; v.p = c;'):
  O.append((K+'struct E3 { void* p; u32 id; int x; }; struct F3 { int z[14]; int (*m_56)(void*); int y[4]; void (*m_76)(void*, u16); }; extern "C" { extern F3* g_01531658_; void* memset(void*, int, u32); }\nstatic inline void nt(Cn* c, u16 id) { if (c->m_1240) { E3 v; memset(&v, 0, 12); %s c->m_1240(&v); } }\n'%od,'if (!c) return; if (c->m_1092 != 2) { if (g_01531658_ && g_01531658_->m_56(c)) g_01531658_->m_76(c, id); return; } c->m_1068 &= ~1; nt(c, id);'))
go('00a30804','u16 id, Cn* c','tP2Cn',O,'void')

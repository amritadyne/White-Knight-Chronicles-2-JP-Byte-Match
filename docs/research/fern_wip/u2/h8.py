exec(open(__import__('os').environ['S']+'/u2/f00.py').read())
U=lambda n,a: stub('u32','stub_'+n,a)
IN=stub('int','stub_00a3ca28','Dv*'); D0=stub('void','stub_00a3d0cc','u32, u32, int'); D1=stub('void','stub_00a3d0cc','int, int, int')
C70=stub('u32','stub_00a3ca70','Dv*, int*')
MA='struct Ma { int v; } __attribute__((may_alias));\n'
CKs=' if (!stub_00a3ca28(d)) return 2; if (d->m_12 != 0 && d->m_12 != 2) return 50005; if (!d->m_32 && !d->m_12) { int n = 0; u32 r = stub_00a3ca70(d, &n); if (r) return r; if (!n) { *o = 0; return 0; } d->m_32 = 1; } '
Zs=('*o = 0;','((Ma*)o)->v = 0;')
O=[(MA+DV+FT(36,'int, void*, void*, u32*')+IN+D0+C70,z+' if (!a) return 2; if (!b) return 2;'+CKs+'u32 r = g_0153165c_->m_f(d->m_8, a, b, o); if (r) return r; stub_00a3d0cc(0, *o, 40); return 0;') for z in Zs]
O+=[(h,b.replace('if (!b) return 2; if (!stub_00a3ca28(d)) return 2;','if (!b || !stub_00a3ca28(d)) return 2;')) for h,b in O]
go('00a3d470','Dv* d, void* a, void* b, u32* o','P2DvPvS1_Pj',O,'u32')
O=[(MA+DV+FT(16,'int, void*, void*, u32*')+IN+D0+C70,z+CKs+'u32 r = g_0153165c_->m_f(d->m_8, a, b, o); if (r) return r; stub_00a3d0cc(*o, 0, 40); return 0;') for z in Zs]
go('00a3dbe8','Dv* d, void* a, void* b, u32* o','P2DvPvS1_Pj',O,'u32')
O=[]
for r8 in ('u32','int'):
 F2='struct Fz { int z[5]; u32 (*m_20)(int, u64, void*, void*, void*, %s*); int y[15]; u32 (*m_84)(u64); }; extern "C" { extern Fz* g_0153165c_; }\n'%r8
 for b in ('u32 r = 2; u32 q = g_0153165c_->m_84(k); if (q == 0) { *o = 0; if (b && stub_00a3ca28(d)) { r = 50005; if (d->m_12 == 1) { r = g_0153165c_->m_20(d->m_8, k, a, b, c, o); if (r == 0) stub_00a3d0cc(*o, 0, 28); } } } return r;','if (g_0153165c_->m_84(k)) return 2; *o = 0; if (!b || !stub_00a3ca28(d)) return 2; if (d->m_12 != 1) return 50005; u32 r = g_0153165c_->m_20(d->m_8, k, a, b, c, o); if (r == 0) stub_00a3d0cc(*o, 0, 28); return r;'): O.append((DV+F2+IN+(D0 if r8=='u32' else D1),b.replace('u32* o','%s* o'%r8).replace('*o = 0','*(int*)o = 0')))
go('00a3da6c','Dv* d, u64 k, void* a, void* b, void* c, int* o','P2DvyPvS1_S1_Pi',O[2:],'u32'); go('00a3da6c','Dv* d, u64 k, void* a, void* b, void* c, u32* o','P2DvyPvS1_S1_Pj',O[:2],'u32')
QQ='struct Qq { u32 m_0, m_4, m_8, m_12, m_16; int m_20, m_24; };\nextern "C" %s fn_00bc8580(void*, const void*, u32);\n'
O=[]
for mr in ('void*','void'):
 for b in ('if (!p || !q || !n) return 2; u32 a = 0, k = 0; u32 r = stub_00a3be08(q, &a); if (r) return r; if (n > a) return 200; u32 e = stub_00a3be30(q, &k); if (e) return e; if (n <= k) { M(p, (void*)(q->m_16 + q->m_0), n); return r; } M(p, (void*)(q->m_16 + q->m_0), k); M((char*)p + k, (void*)q->m_16, n - k); return r;','if (!p || !q || !n) return 2; u32 a = 0, k = 0; u32 r = stub_00a3be08(q, &a); if (r == 0) { if (n > a) return 200; u32 e = stub_00a3be30(q, &k); if (e) r = e; else if (n > k) { M(p, (void*)(q->m_16 + q->m_0), k); M((char*)p + k, (void*)q->m_16, n - k); } else M(p, (void*)(q->m_16 + q->m_0), n); } return r;'):
  O.append((QQ%mr+U('00a3be08','Qq*, u32*')+U('00a3be30','Qq*, u32*'),b.replace('M(','fn_00bc8580(')))
O+=[(h,b.replace('(char*)p + k','(void*)((u32)p + k)')) for h,b in O]
go('00a3c0fc','void* p, Qq* q, u32 n','PvP2Qqj',O,'u32')
O=[]
for mr in ('void*','void'):
 for b in ('if (!q || !p || !n) return 2; u32 a = 0; u32 r = stub_00a3be90(q, &a); if (r) return r; if (n > a) return 200; u32 k = q->m_8 - q->m_4; if (n <= k) { M((void*)(q->m_4 + q->m_16), p, n); q->m_4 += n; q->m_12 += n; if (q->m_4 == q->m_8) q->m_4 = 0; return r; } M((void*)(q->m_4 + q->m_16), p, k); q->m_12 += k; n -= k; M((void*)q->m_16, (char*)p + k, n); q->m_4 = n; q->m_12 += n; return r;',):
  O.append((QQ%mr+U('00a3be90','Qq*, u32*'),b.replace('M(','fn_00bc8580(')))
O+=[(h,b.replace('(char*)p + k','(void*)((u32)p + k)')) for h,b in O]
O+=[(h,b.replace('q->m_4 = 0;','q->m_4 = r;')) for h,b in O]
O+=[(h,b.replace('n -= k; M((void*)q->m_16, (char*)p + k, n); q->m_4 = n; q->m_12 += n;','M((void*)q->m_16, (char*)p + k, n - k); q->m_4 = n - k; q->m_12 += n - k;')) for h,b in O]
go('00a3c25c','Qq* q, void* p, u32 n','P2QqPvj',O,'u32')
O=[('extern "C" { extern const char g_01263998_[35]; } struct C35 { char c[35]; };\n',b) for b in ('if (!p) return 3; *(C35*)p = *(const C35*)g; return 0;',)]
K='struct Cn { char z[1068]; u32 m_1068; char x[20]; int m_1092; int m_1096; int m_1100; char w[136]; void (*m_1240)(void*); int m_1244; };\n'
O=[(K+'struct F1 { int z[22]; u32 (*m_88)(int, void*); u32 (*m_92)(int, void*); }; struct F2 { int z[9]; u32 (*m_36)(int, void*); }; extern "C" { extern F1* g_01531654_; extern F2* g_01531664_; u32 fn_00a2e6f8(u32); }\n',b) for b in ('if (c->m_1092 == 2) return fn_00a2e6f8(g_01531664_->m_36(c->m_1100, a)); u32 r = fn_00a2e6f8(g_01531654_->m_88(c->m_1096, a)); if (r) return r; return fn_00a2e6f8(g_01531654_->m_92(c->m_1096, b));','if (c->m_1092 != 2) { u32 r = fn_00a2e6f8(g_01531654_->m_88(c->m_1096, a)); if (r) return r; return fn_00a2e6f8(g_01531654_->m_92(c->m_1096, b)); } return fn_00a2e6f8(g_01531664_->m_36(c->m_1100, a));')]
go('00a2f358','Cn* c, void* a, void* b','P2CnPvS1_',O,'u32')
O=[]
for od in ('v.p = c; v.id = id; v.x = c->m_1244;','v.id = id; v.p = c; v.x = c->m_1244;','v.x = c->m_1244; v.id = id; v.p = c;','v.x = c->m_1244; v.p = c; v.id = id;'):
 for z in ('E3 v = { 0 };','E3 v; memset(&v, 0, 12);'):
  O.append((K+'struct E3 { void* p; u32 id; int x; }; struct F3 { int z[14]; int (*m_56)(void*); int y[4]; void (*m_76)(void*, u16); }; extern "C" { extern F3* g_01531658_; void* memset(void*, int, u32); }\n','if (!c) return; if (c->m_1092 != 2) { if (g_01531658_ && g_01531658_->m_56(c)) g_01531658_->m_76(c, id); return; } c->m_1068 &= ~1; if (c->m_1240) { %s %s c->m_1240(&v); }'%(z,od)))
go('00a30804','u16 id, Cn* c','tP2Cn',O,'void')

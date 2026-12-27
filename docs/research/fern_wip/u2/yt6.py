exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
AL='struct Al { virtual void* v0(u32, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap { u32 a[2]; Al* m_8; u32 m_12; void (*m_16)(void*, void*, u32); u32 m_20, m_24; }; extern Ap g_0141c5d8_;\n'
O=[]
h=AL+'struct Da { char z[392]; u32 m_392; }; extern "C" void fn_00adea8c(const char*, ...);\n'
FS=lambda q:'g_0141c5d8_.m_8->v4(%s, p->m_392 | 0x10640100, 0, 0);'%q
for t in ('if (o) %s void* r = g_0141c5d8_.m_8->v0(n, p->m_392 | 0x10640100, 0, 0); if (r && ((u32)r & ((1 << p->m_392) - 1))) { fn_00adea8c("fios dearchiver: allocator did not return a buffer"); %s r = 0; } return r;',
 'if (o) %s void* r = g_0141c5d8_.m_8->v0(n, p->m_392 | 0x10640100, 0, 0); if (!r) return 0; if ((u32)r & ((1 << p->m_392) - 1)) { fn_00adea8c("fios dearchiver: allocator did not return a buffer"); %s return 0; } return r;'):
 for x in ('1 <<','1u <<'):
  O.append((h,(t%(FS('o'),FS('r'))).replace('1 <<',x)))
A('00abec00','Da* p, void* o, u32 n','P2DaPvj',O,'void*',900)
O=[]
h='struct Nd { Nd* m_0; char z[136]; char m_140[256]; int m_396; char m_400[88]; }; struct Da { char z[316]; Nd* m_316; }; extern "C" { u32 fn_00bc8710(const char*); int fn_00bcdd80(const char*, const char*, u32); void* fn_00bc8580(void*, const void*, u32); }\n'
for t in ('int n = fn_00bc8710(s); for (Nd* e = p->m_316; e; e = e->m_0) if (e->m_396 == n && !fn_00bcdd80(e->m_140, s, n)) { if (o) CP return 1; } return 0;',):
 for c in ('fn_00bc8580(o, e->m_400, 88);','*(Sg*)o = *(Sg*)e->m_400;'):
  for k in ('int n','u32 n'):
   O.append((h+'struct Sg { u64 a[11]; };\n',t.replace('CP',c).replace('int n',k)))
A('00abedc8','Da* p, const char* s, void* o','P2DaPKcPv',O,'int',900)
O=[]
h='struct Pl { char z[28]; char** m_28; u32 m_32, m_36; }; struct Da { char z[492]; Pl m_492; }; extern "C" { u32 fn_00bc8710(const char*); int fn_00bcdd80(const char*, const char*, u32); char* fn_00bcdd30(const char*, int); }\n'+stub('void','stub_00ac7a50','char*, const char*, int')
for ix in ('u32 k = i < p->m_492.m_36 ? i : 0; const char* q = p->m_492.m_28[k];','const char* q = p->m_492.at(i);'):
 for nn in ('int n = fn_00bc8710(s); if (n == 1) n = 0;','int n = fn_00bc8710(s); n = n == 1 ? 0 : n;','int n = fn_00bc8710(s); if (n != 1) ; else n = 0;'):
  h1=h.replace('u32 m_32, m_36; };','u32 m_32, m_36; char* at(u32 i) { return m_28[i < m_36 ? i : 0]; } };')
  O.append((h1,nn+ix+' int c = fn_00bcdd80(q, s, n); if (c || q[n] != 47) return 0; if (o) { stub_00ac7a50(o, s, 256); o[n] = 47; stub_00ac7a50(o + n + 1, q + n + 1, 256 - (n + 1)); char* z = fn_00bcdd30(o + n + 1, 47); if (z) *z = 0; } return 1;'))
A('00abefd0','Da* p, u32 i, const char* s, char* o','P2DajPKcPc',O,'int',900)
O=[]
h='struct Bf { int m_0; void* m_396; int m_400; int m_404; u8 m_408; }; '
h='struct Bs { void* m_12; int z; int m_20, m_24; }; struct Sl { u32 m_0; int m_4; int y; u8 m_12; int m_16, m_20, m_24; int w; }; struct Da { char z[328]; char m_328[40]; char m_368[28]; Sl m_396[2]; }; extern "C" void fn_00ae00d0(void*, void*, s64);\n'
h='struct Sl { void* m_0; int m_4; int m_8; int m_12; u8 m_16; int m_20, m_24, m_28; }; struct Da { char z[328]; char m_328[40]; char m_368[28]; Sl m_396[2]; }; extern "C" void fn_00ae00d0(void*, void*, s64);\n'
for u in ('Sl* e = &p->m_396[i];',''):
 E='e->' if u else 'p->m_396[i].'
 O.append((h,('for (;;) { int i; for (i = 0; i < 2; i++) { %s if (Em_0 && Em_4 == a && Em_20 == b && Em_24 == c && Em_28 == d && Em_16 == k) { if (Em_12) break; Em_8++; return Em_0; } } if (i == 2) return 0; fn_00ae00d0(p->m_368, p->m_328, 0); }'%u).replace('Em_',E+'m_')))
 O.append((h,('l: for (int i = 0; i < 2; i++) { %s if (Em_0 && Em_4 == a && Em_20 == b && Em_24 == c && Em_28 == d && Em_16 == k) { if (Em_12) { fn_00ae00d0(p->m_368, p->m_328, 0); goto l; } Em_8++; return Em_0; } } return 0;'%u).replace('Em_',E+'m_')))
A('00abf6c4','Da* p, int k, int a, int b, int c, int d','P2Daiiiii',O,'void*',900)

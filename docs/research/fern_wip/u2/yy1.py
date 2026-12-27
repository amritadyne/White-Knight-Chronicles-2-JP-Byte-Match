exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
LG='extern "C" { extern int g_0141b690_[]; extern int g_0143156c_[]; int fn_00aa5d44(int, const char*, int, const char*, ...); }\n'
FI='"d:/prj/sgx/newsgsys/source/sgx/sgxbus.c"'
O=[]
h='struct Th { Th* m_0; Th* m_4; int z; int m_12; s16 m_16; s16 m_18; int y; void* m_24; int m_28; int x; int m_36; int w[7]; void (*m_68)(int, int); }; struct Gg { int z[5]; Th* m_20; }; extern "C" { extern Gg g_01534a84_; Th* fn_00a799c0(int, const char*); }\n'+stub('void','stub_00a92520','')+stub('void','stub_00a91634','')+stub('void','stub_00aa47f0','void*')
RM='if (t->m_0 != t) { t->m_0->m_4 = t->m_4; t->m_4->m_0 = t->m_0; t->m_4 = t; t->m_0 = t; }'
IN='static inline void rm(Th* t) { %s }\nstatic inline void ad(Th** h, Th* t) { t->m_4 = (Th*)h; t->m_0 = *h; t->m_0->m_4 = t; t->m_4->m_0 = t; }\nstatic inline void ad2(Th* h, Th* t) { Th* n = h->m_0; t->m_4 = h; t->m_0 = n; n->m_4 = t; t->m_4->m_0 = t; }\n'%RM
for ad in ('ad(&g_01534a84_.m_20, t);','ad2((Th*)&g_01534a84_.m_20, t);'):
 for w in ('do { X k = n; } while (k >= 0);','for (;;) { X if (n < 0) return; k = n; }'):
  O.append((h+IN,w.replace('X','Th* t = fn_00a799c0(k, "Free"); if (!t) return; stub_00a92520(); if (--t->m_16 > 0) { stub_00a91634(); return; } void* a = t->m_24; void (*cb)(int, int) = t->m_68; int n = t->m_18; int b = t->m_28; int c = t->m_36; t->m_12 = 0; rm(t); %s stub_00a91634(); if (a) { b = 0; stub_00aa47f0(a); } if (cb) cb(b, c);'%ad)))
A('00a7a920','int k','i',O,'void',900)
O=[]
h='struct Bk { int z[12]; int m_48; void* m_52; int m_56; void* m_60; };\n'+stub('int','stub_00a7bb04','void*, int, const char*')
T='int r = stub_00a7bb04(b->m_52, b->m_48, n); if (r >= 0) return r; r = stub_00a7bb04(b->m_60, b->m_56, n); if (r < 0) return r; return r + b->m_48;'
for kk in ('int k = n[1] - 48; if (k >= lim) return -1; return r + (k * b->m_56 + b->m_48);','int k = n[1] - 48; if (k < lim) return r + (k * b->m_56 + b->m_48); return -1;','int k = n[1] - 48; if (k >= lim) return -1; return b->m_48 + k * b->m_56 + r;'):
 a="if (n[1] == '.') return stub_00a7bb04(b->m_52, b->m_48, n + 2);"
 c="if (n[1] >= '0' && n[1] <= '7' && n[2] == '.') { int r = stub_00a7bb04(b->m_60, b->m_56, n + 3); if (r < 0) return -1; %s }"%kk
 O.append((h,"if (*n == 'm') { %s } else if (*n == 'c') { %s } %s"%(a,c,T)))
 O.append((h,"if (n[0] == 'm' && n[1] == '.') return stub_00a7bb04(b->m_52, b->m_48, n + 2); if (n[0] == 'c' && n[1] >= '0' && n[1] <= '7' && n[2] == '.') { %s } %s"%(c[c.index('{')+1:-1],T)))
 O.append((h,"switch (*n) { case 'm': %s break; case 'c': %s break; } %s"%(a,c,T)))
A('00a7bbc8','Bk* b, const char* n, int lim','P2BkPKci',O,'int',900)
O=[]
h='struct Sz { int z[7]; u32 m_28, m_32; }; struct En { int z[2]; Sz* m_8; char y[36]; s8 m_48, m_49, m_50, m_51; char x[88]; void* m_140; void* m_144; }; struct Gg { int z[16]; En* m_64; int m_68; int y; int m_76; }; extern Gg g_01534ab0_; extern "C" void* fn_00bc80a0(void*, int, u32);\n'+LG+stub('void','stub_00a92520','')+stub('void','stub_00a91634','')
for nw in ('int nw = on ? old | m : old & ~m;','if (on) m = old | m; else m = old & ~m; int nw = m;'):
 for ab in ('int a = 8;','int a = 8, a2 = 8;'):
  s2='a = a2 = 24;' if 'a2' in ab else 'a = 24;'
  O.append((h,'if (k >= 0 && k <= g_01534ab0_.m_68 - 1) { En* e = &g_01534ab0_.m_64[k]; int old = e->m_51; %s if (nw != old) { e->m_51 = nw; %s if (!on) { if (e->m_140) fn_00bc80a0(e->m_140, 0, e->m_8->m_28); if (e->m_144) { fn_00bc80a0(e->m_144, 0, e->m_8->m_32); %s } } stub_00a92520(); e->m_48 |= a; g_01534ab0_.m_76 |= %s; stub_00a91634(); } return 1; } if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], %s, 2288, "out of range effect id (%%d)\\n", k); return 0;'%(nw,ab,s2,'a2' if 'a2' in ab else 'a',FI)))
A('00a7be34','int k, int m, int on','iii',O,'int',900)
O=[]
h='struct En { int z[5]; }; struct Bk { int z[12]; int m_48; En* m_52; int m_56; En* m_60; }; extern "C" Bk* fn_00a7b77c(int, const char*);\n'+stub('int','stub_00a7bbc8','Bk*, const char*, int')+stub('int','stub_00a7d34c','En*, const char*')
for p in ('En* e = i < b->m_48 ? &b->m_52[i] : &b->m_60[(i - b->m_48) % b->m_56];','En* e; if (i < b->m_48) e = &b->m_52[i]; else e = &b->m_60[(i - b->m_48) % b->m_56];','En* e; if (i >= b->m_48) { i -= 0; e = b->m_60 + (i - b->m_48) % b->m_56; } else e = b->m_52 + i;'):
 O.append((h,'Bk* b = fn_00a7b77c(k, 0); if (b) { int i = stub_00a7bbc8(b, n, 0); if (i >= 0) { %s int v = stub_00a7d34c(e, p); if (oi) *oi = i; if (op) *op = v; return 1; } } return 0;'%p))
A('00a7d5a4','int k, const char* n, const char* p, int* oi, int* op','iPKcS0_PiS1_',O,'int',900)
O=[]
h=LG+'extern "C" { int fn_00a95e00(const char*, int*, int*, int*, int*); int fn_00a7ed18(int, int, void*, void*); }\n'+stub('int','stub_00a94ce8','int, const char*, int*, int*, int*')
er='if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], %s, 1874, "unknown bus setup name (%%s)\\n", n); return 0;'%FI
O=[(h,'int x, y, z; if (k < 0) { if (!fn_00a95e00(n, &k, &x, &y, &z)) goto er; } if (k >= 0) { if (!stub_00a94ce8(k, n, &x, &y, &z)) goto er; } if (x != 16) goto er; return fn_00a7ed18(k, y, a, b); er: '+er),
(h,'int x, y, z; if ((k >= 0 || fn_00a95e00(n, &k, &x, &y, &z)) && (k < 0 || stub_00a94ce8(k, n, &x, &y, &z)) && x == 16) return fn_00a7ed18(k, y, a, b); '+er)]
A('00a7ee80','int k, const char* n, void* a, void* b','iPKcPvS1_',O,'int',900)
h='struct Gg { int m_0; void* m_4; void* m_8; int m_12, m_16; int* m_20; int m_24; int m_28; int m_32; int z[11]; int m_80; int y[11]; int m_128; int x[13]; int* m_184; int m_188; int w[5]; }; extern Gg g_01534ab0_; extern "C" { void* fn_00bc80a0(void*, int, u32); int fn_00aa5bb0(int, const char*, int*, int); int* fn_00aa6780(int, int); void fn_00a7c82c(); }\n'+stub('int','stub_00a7fc2c','const char*, void (*)(), int, int')+stub('void','stub_00a7d0ec','')
c='if (g_01534ab0_.m_0) return 0; fn_00bc80a0(&g_01534ab0_, 0, sizeof(g_01534ab0_)); int v; fn_00aa5bb0(k, "sgx-bus-nmod", &g_01534ab0_.m_24, 32); fn_00aa5bb0(k, "sgx-bus-show-copy", &g_01534ab0_.m_188, 0); fn_00aa5bb0(k, "sgx-bus-temp-size", &v, 16384); g_01534ab0_.m_4 = &g_01534ab0_.m_4; g_01534ab0_.m_8 = &g_01534ab0_.m_4; g_01534ab0_.m_12 = -1; g_01534ab0_.m_16 = 0; g_01534ab0_.m_0 = 1; g_01534ab0_.m_32 = -1; g_01534ab0_.m_80 = -1; g_01534ab0_.m_128 = -1; '
O=[(h,c+'if ((g_01534ab0_.m_184 = fn_00aa6780(v, 0)) && (g_01534ab0_.m_20 = fn_00aa6780(g_01534ab0_.m_24 * 4, 1))) { g_01534ab0_.m_28 = stub_00a7fc2c("user", fn_00a7c82c, 0, 0); return 1; } stub_00a7d0ec(); return 0;'),
(h,c+'g_01534ab0_.m_184 = fn_00aa6780(v, 0); if (!g_01534ab0_.m_184) goto er; g_01534ab0_.m_20 = fn_00aa6780(g_01534ab0_.m_24 * 4, 1); if (!g_01534ab0_.m_20) goto er; g_01534ab0_.m_28 = stub_00a7fc2c("user", fn_00a7c82c, 0, 0); return 1; er: stub_00a7d0ec(); return 0;')]
O+=[(a.replace('extern Gg g_','extern "C" { extern Gg g_').replace('01534ab0_; extern','01534ab0_; } extern'),b) for a,b in O]
A('00a7fe54','int k','i',O,'int',900)

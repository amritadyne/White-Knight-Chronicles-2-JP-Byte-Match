exec(open(__import__('os').environ['S']+'/u2/base6.py').read())
import sys
GS='struct Q64 { char z[64]; }; struct Q144 { char z[144]; }; struct Lp { int z[3]; int m_12[15]; }; struct Gd { char z[20]; int m_20; int y[2]; Lp m_32; Q64 m_104[16]; Q144 m_1128[1]; }; '
H=E0+GS+'extern Gd g_01538dd0_; extern "C" { void fn_00a9ea8c(); int fn_00a90210(int); }\n'
C='g_01538dd0_.m_32.m_12[g_01538dd0_.m_20]'
H1=H+'static inline int ck(int k) { if (k >= 0) return k; k = C; if (k >= 0) return k; return 0; }\nstatic inline int cl(int k) { if (k < 0) { k = C; if (k < 0) return 0; } return k; }\nstatic inline int cc(int k) { k = C; if (k < 0) return 0; return k; } static inline int cd(int k) { return k < 0 ? cc(k) : k; }\n'.replace('C;',C+';')
for a,n,T in (('00aa4ce4','m_1128','Q144'),('00aa4d38','m_104','Q64')):
  H=H1
  E(a,'int k','i',[q.replace('N',n).replace('C',C) for q in ('return &g_01538dd0_.N[ck(k)];','return &g_01538dd0_.N[cl(k)];','return &g_01538dd0_.N[cd(k)];','return &g_01538dd0_.N[k < 0 ? (C < 0 ? 0 : C) : k];','return &g_01538dd0_.N[k >= 0 ? k : C >= 0 ? C : 0];','k = ck(k); return &g_01538dd0_.N[k];','int i = k; if (k < 0) { i = C; if (i < 0) i = 0; } return &g_01538dd0_.N[i];','if (k < 0) k = C; if (k < 0) k = 0; return &g_01538dd0_.N[k];','Q* t = g_01538dd0_.N; if (k < 0) k = C; if (k < 0) k = 0; return t + k;'.replace('Q*',T+'*'))],T+'*')
H=E0+GS+'extern Gd g_01538dd0_; extern "C" { void fn_00a9ea8c(); int fn_00a90210(int); }\n'
L=LOG('sgxsys.c',1100,'unknown output mode (%d)\\n','k')
E('00aa6520','int k','i',['int o = g_01538dd0_.m_20; %s if ((u32)k > 14) { %s return -1; } if (g_01538dd0_.m_20 != k) { g_01538dd0_.m_20 = k; fn_00a9ea8c(); } return o;'%(x,L) for x in ('if (k >= 16 && k <= 18) k = fn_00a90210(k);','switch (k) { case 16: case 17: case 18: k = fn_00a90210(k); }','switch (k) { case 16: case 17: case 18: k = fn_00a90210(k); break; default: break; }','if (k == 16 || k == 17 || k == 18) k = fn_00a90210(k);')]+['int o = g_01538dd0_.m_20; switch (k) { case 16: case 17: case 18: k = fn_00a90210(k); } if (k >= 0 && k <= 14) { if (g_01538dd0_.m_20 != k) { g_01538dd0_.m_20 = k; fn_00a9ea8c(); } return o; } %s return -1;'%L],'int')
H='extern short g_0141b85c_[]; extern int g_0141b6d8_[];\n'
O=[]
for q in ('int h = 0, l = 128; if (c >= -6144) { if (c > 6144) c = 6144; int n = __builtin_abs(c); if (c R 0) { h = (n >> 7) + 48; l = (n & 127) + 128; } else { h = 48 - (n >> 7); l = 128 - (n & 127); } }','int h = 0, l = 128; if (c >= -6144) { if (c > 6144) c = 6144; int n = __builtin_abs(c); l = n & 127; h = n >> 7; if (c R 0) { l += 128; h += 48; } else { l = 128 - l; h = 48 - h; } }','int h, l; if (c < -6144) { h = 0; l = 128; } else { if (c > 6144) c = 6144; int n = c < 0 ? -c : c; l = n & 127; h = n >> 7; if (c R 0) { l += 128; h += 48; } else { l = 128 - l; h = 48 - h; } }','int h = 0, l = 128; if (c >= -6144) { if (c > 6144) c = 6144; int n = c < 0 ? -c : c; l = n & 127; h = n >> 7; if (c R 0) { l += 128; h += 48; } else { l = 128 - l; h = 48 - h; } }'):
  for r in ('>=','>'): O+=[q.replace(' R ',' %s '%r)+' return g_0141b85c_[l] * g_0141b6d8_[h] >> 12;']
E('00aa4d84','int c','i',O,'int')
H=''
E('00aa509c','int k','i',['int r; switch (k) { case 5: r = 6; break; case 6: r = 1536; break; case 3: r = 28; break; default: r = 1; break; } return r;','int r = 6; if (k == 5) return r; r = 1536; if (k == 6) return r; r = 1; if (k == 3) r = 28; return r;','int r = 1; if (k == 5) r = 6; else if (k == 6) r = 1536; else if (k == 3) r = 28; return r;','int r; if (k == 5) r = 6; else if (k == 6) r = 1536; else if (k == 3) r = 28; else r = 1; return r;','if (k == 5) return 6; if (k == 6) return 1536; if (k != 3) return 1; return 28;','int r = 6; if (k != 5) { r = 1536; if (k != 6) { r = 1; if (k == 3) r = 28; } } return r;'],'int')
H=LE+'struct Hd { char z[8]; u8 m_8; signed char m_9; char y[6]; u32 m_16, m_20; char x[20]; u32 m_44; };\n'+stub('int','stub_00aa4f48','int, int, int, int, int, int')
E('00aa50d4','Hd* h, int n','P2Hdi',['if (h->m_8 != 6 || n < 0) return -1; int c = h->m_9; int m = stub_00aa4f48(6, c, le(h->m_16), le(h->m_20), 0, le(h->m_44)); int d = c > 2 ? 637 : 256; if (n + d > m) n = m - d; return n;'],'int')
H='struct Gd { char z[40]; u32 m_40; }; extern Gd g_01538dd0_; extern "C" { void fn_00a92494(u32); void fn_00aa0854(float); void fn_00a9baf0(float); void fn_00a870e8(float); void fn_00a803bc(float); void fn_00a89a68(float, int); void fn_00aa0630(float); void fn_00a915ac(u32); }\n'
E('00aa53b0','float v, int t','fi',['fn_00a92494(g_01538dd0_.m_40); %s fn_00aa0854(v); fn_00a9baf0(v); fn_00a870e8(v); fn_00a803bc(v); fn_00a89a68(v, t); fn_00aa0630(v); fn_00a915ac(g_01538dd0_.m_40);'%q for q in ('if (!(v < 1.0f)) v = 1.0f; else if (v < 0.0f) v = 0.0f;',)])
H=stub('const char*','stub_00aa56f0','const char*, char*, const char*, const char*')
E('00aa5934','const char* s, char* o','PKcPc',['const char* r; do { r = stub_00aa56f0(s, o, "@1", "@2"); s = r; } while (*r && !*o); return s;'.replace('"@1"',x).replace('"@2"',y) for x,y in (('(const char*)(u32)";"','(const char*)(u32)"\\r\\t "'),)]+['const char* a = ";"; const char* b = "\\r\\t "; for (;;) { s = stub_00aa56f0(s, o, a, b); if (!*s) break; if (*o) break; } return s;','for (;;) { s = stub_00aa56f0(s, o, ";", "\\r\\t "); if (!s[0] || o[0]) return s; }'],'const char*')
H='typedef long long s64; typedef unsigned long long u64; extern "C" { void fn_00a92520(); void fn_00a91634(); }\nstatic inline s64 gt(u16* p) { return ((s64)p[2] << 32) | (p[1] << 16) | p[0]; } static inline void st(u16* p, s64 m) { p[0] = m; p[1] = m >> 16; p[2] = m >> 32; }\nstruct Mk { u16 a, b, c; }; static inline void sm(Mk* p, u32 b) { s64 m = ((s64)p->c << 32) | (p->b << 16) | p->a; m |= 1LL << b; p->a = m; p->b = m >> 16; p->c = m >> 32; }\n'.replace('u16','unsigned short')
E('00aa6dcc','unsigned short* p, u32 b','Ptj',['if (b - 6 <= 31) { fn_00a92520(); st(p, gt(p) | (1LL << b)); fn_00a91634(); }','if (b - 6 > 31) return; fn_00a92520(); st(p, gt(p) | ((s64)1 << b)); fn_00a91634();'])
E('00aa6dcc','Mk* p, int b','P2Mki',['if ((u32)(b - 6) <= 31) { fn_00a92520(); sm(p, b); fn_00a91634(); }','if ((u32)(b - 6) <= 31) { fn_00a92520(); s64 m = ((s64)p->c << 32) | (p->b << 16) | p->a; m |= 1LL << b; p->a = m; p->b = m >> 16; p->c = m >> 32; fn_00a91634(); }'])
print(open(S+'/keep/hj_00aa6dcc.cpp').read()[-500:])
r,D=bat.score('00aa6dcc',[open(S+'/keep/hj_00aa6dcc.cpp').read()]); bat.show('00aa6dcc',D[0],2400)
O=[]
for h in ('int m_140[8][32][4];','struct { int a, b, n, c; } m_140[8][32];'):
  H='struct Rg { int a, b, n, c; }; struct Gt { char z[12]; Rg m_12[8]; %s }; extern Gt g_01539b38_;\n'%h
  L4=('g_01539b38_.m_140[ch][i][%d] = %s;' if '[4]' in h else 'g_01539b38_.m_140[ch][i].%s = %s;')
  N=(0,1,2,3) if '[4]' in h else 'abnc'
  O=[]
  for od in ((0,1,2,3),(3,2,1,0),(0,3,2,1)):
    V=('a','e','e - a + 1','a')
    for dv in ('','int l = e - a + 1; '):
      V2=V if not dv else ('a','e','l','a')
      O.append('int e = a + n - 1; if (ch <= 7 && a <= e) { %s%s for (int i = 0; i < 32; i++) { %s } return n; } return 0;'%(dv,' '.join('g_01539b38_.m_12[ch].%s = %s;'%('abnc'[k],V2[k]) for k in od),' '.join(L4%(N[k],V2[k]) for k in od)))
  E('00aa747c','u32 ch, int a, int n','jii',O,'int')
H='extern int g_0141c3d0_[]; struct Er { char z[16]; const char* m_16; u32 m_20; int y[2]; int m_32; }; extern "C" { void fn_00aacdf8(const char*, Er*); void fn_00aad798(u32, const char*, char*, int); void fn_00aad7d4(const char*, long long); }\n'+stub('int','stub_00aad9d4','char*, u32, int')
E('00aadeb8','u32 a, int, Er* e','jiP2Er',['char b[512]; if (g_0141c3d0_[0] & 8) fn_00aacdf8("Host enument", e); fn_00aad798(a, e->m_16, b, 512); T r = stub_00aad9d4(b, e->m_20, e->m_32); if (r < 0) { if (g_0141c3d0_[0] & 8) fn_00aad7d4("Host enument (%X)\\n", r); return -1; } return r;'.replace('T',T) for T in ('int','long long')],'long long')
H='struct Rx { int a, m_4; }; extern const char* g_0135498c_[]; extern "C" { Rx* fn_00aabb8c(void*, const char*); int fn_00ab0f9c(int, const char*); }\nstatic inline const char* nm() { return g_0135498c_[0]; } static inline void sv(void* a, int v, const char* s) { Rx* r = fn_00aabb8c(a, s); if (r && fn_00ab0f9c(v, s) >= 0) r->m_4 = v; }\n'
E('00aabe78','void* a, int v','Pvi',['sv(a, v, g_0135498c_[0]);','sv(a, v, nm());','const char* s = g_0135498c_[0]; Rx* r = fn_00aabb8c(a, s); if (!r) return; if (fn_00ab0f9c(v, s) < 0) return; r->m_4 = v;'])
H='typedef unsigned long long u64; struct Rq { u64 a, b; char* m_16; char* m_20; int m_24, m_28; int m_32, m_36; }; extern "C" { void fn_00aabf70(int, int, Rq*); }\nextern "C" int fn_00ab18e4(void*, int*, int*, char*); static inline void zr(u64* p) { p[0] = 0; p[1] = 0; p[2] = 0; p[3] = 0; p[4] = 0; } struct R8 { u64 q[5]; }; static inline void z8(R8* p) { p->q[0] = p->q[1] = p->q[2] = p->q[3] = p->q[4] = 0; }\nstatic inline void rq(int h, char* b, char* o, int n) { Rq q; zr((u64*)&q); q.m_16 = b; q.m_20 = o; q.m_32 = n; fn_00aabf70(h, 2, &q); }\n'
E('00ab2ea0','void* p, char* o, int n','PvPci',['int a, h; Rq q; char b[512]; o[0] = 0; if (fn_00ab18e4(p, &a, &h, b) >= 0) { zr((u64*)&q); q.m_16 = b; q.m_20 = o; q.m_32 = n; fn_00aabf70(h, 2, &q); }','int a, h; Rq q; char b[512]; o[0] = 0; if (fn_00ab18e4(p, &a, &h, b) >= 0) { z8((R8*)&q); q.m_16 = b; q.m_20 = o; q.m_32 = n; fn_00aabf70(h, 2, &q); }','int a, h; char b[512]; o[0] = 0; if (fn_00ab18e4(p, &a, &h, b) >= 0) rq(h, b, o, n);'])

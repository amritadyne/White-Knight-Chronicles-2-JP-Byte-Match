exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
t=open(S+'/u2/y4.py').read(); exec(t[t.index("S9="):t.index("def go(")])
S9='typedef long long s64; struct Sn { char z[12]; u32 m_12; char z0[2]; s16 m_18; int m_20; char z1[36]; char m_60[228]; u8 m_288, m_289; char z2[14]; int m_304; char z3[232]; int m_540; s64 m_544; float m_552, m_556, m_560; u8 m_564[4]; } __attribute__((aligned(16))); extern "C" { Sn* fn_00a9c84c(int, const char*); void fn_00aa6e64(void*, int, int); void fn_00aa6dcc(void*, int); int fn_00a88508(void*); void fn_00a92520(); void fn_00a91634(); }\n'
B3='static inline bool ck(int i) { if ((u32)i > 3) { %s return false; } return true; }\n'%EE('sgxsnd.c',1996,'out of filter index (%d)','i')
H=DL+S9+B3
q='int q = C; if (v < L) { q = M; if (!(v < W)) q = (int)(X); } K(q);'.replace('C','8192').replace('L','2.0f').replace('M','-8192').replace('W','-2.0f').replace('X','v * 4096.0f').replace('K(','fn_00aa6e64(s->m_60, i + 30, ')
G('00aa2654','int id, int i, float v','iif',['Sn* s = fn_00a9c84c(id, "SetFilterQ"); if (!s) return; if (!ck(i)) return; '+q])
e1=EE('sgxsnd.c',2013,'unknown fileter type (%d)\\n','t'); e2=EE('sgxsnd.c',2021,'unknown fileter type (%d)\\n','t')
O=[]
A='Sn* s = fn_00a9c84c(id, "SetFilterType"); if (!s) return; if (!ck(i)) return; '
for st in ('s->m_564[i] = t; fn_00aa6dcc(s->m_60, i + 26);',):
 O.append(A+'if (fn_00a88508(s)) { if ((u32)t > 127) { %s return; } } else { if ((u32)t > 8) { %s return; } } '%(e1,e2)+st)
 O.append(A+'if (fn_00a88508(s)) { if (t < 0 || t > 127) { %s return; } } else if (t < 0 || t > 8) { %s return; } '%(e1,e2)+st)
G('00aa22cc','int id, int i, int t','iii',O+[(H.replace('u8 m_564','s8 m_564'),o) for o in O])
O=[]
for p in ('if (!(s->m_289 & 8)) { fn_00a92520(); s->m_288 |= 8; s->m_289 = (s->m_289 & ~8) | 8; fn_00a91634(); }','u8* p = &s->m_288; if (!(p[1] & 8)) { fn_00a92520(); p[0] |= 8; p[1] = (p[1] & ~8) | 8; fn_00a91634(); }'):
  O.append('Sn* s = fn_00a9c84c(id, "Release"); if (s) { %s fn_00a92520(); s->m_12 |= 8; fn_00a91634(); }'%p)
IN='static inline void sb(u8* p, int b, int on) { int v = on ? b : 0; if ((p[1] & b) != v) { fn_00a92520(); p[0] |= b; p[1] = (p[1] & ~b) | v; fn_00a91634(); } }\n'
O.append((H+IN,'Sn* s = fn_00a9c84c(id, "Release"); if (s) { sb(&s->m_288, 8, 1); fn_00a92520(); s->m_12 |= 8; fn_00a91634(); }'))
O.append((H+IN,'Sn* s = fn_00a9c84c(id, "Release"); if (!s) return; sb(&s->m_288, 8, 1); fn_00a92520(); s->m_12 |= 8; fn_00a91634();'))
G('00aa2c58','int id','i',O)
O=[]
for hh in (IN,IN.replace('u8* p, ','Sn* s, ').replace('p[0]','s->m_288').replace('p[1]','s->m_289')):
 for tl in ('fn_00a92520(); if (on) s->m_12 |= 4; else s->m_12 &= ~4; fn_00a91634();','fn_00a92520(); if (on) { s->m_12 |= 4; fn_00a91634(); } else { s->m_12 &= ~4; fn_00a91634(); }'):
  O.append((H+hh,'sb(%s, 4, on); '%('&s->m_288' if 'u8* p' in hh else 's')+tl))
G('00aa2760','Sn* s, int on','P2Sni',O)
e=EE('sgxsnd.c',1137,'unknown note (%d,%d,%d)\\n','a','b','c')
H=DL+'extern "C" int fn_00a952ac(int, int, int*);\n'+stub('int','stub_00aa150c','int, int, int, int, int, int')
O=['int n; if (!fn_00a952ac(a, b, &n) || n <= 0) { %s return -2; } return stub_00aa150c(1, a, b, c, d, 0);'%e,'int n; if (fn_00a952ac(a, b, &n) && n > 0) return stub_00aa150c(1, a, b, c, d, 0); %s return -2;'%e,'int n; int r = -2; if (fn_00a952ac(a, b, &n) && n > 0) r = stub_00aa150c(1, a, b, c, d, 0); else { %s } return r;'%e]
O+=[(H+'static inline int er(int a, int b, int c) { %s return -2; }\n'%e,x.replace(e,'').replace('return -2;','return er(a, b, c);')) for x in O[:2]]
G('00aa208c','int a, int b, int c, int d','iiii',O,'int')
G('00aa208c','int a, int b, int c, int d','iiii',O,'s64') if 0 else 0
e=EE('sgxsnd.c',1183,'unknown name (%s)\\n','n')
H=DL+stub('int','stub_00aa150c','int, int, int, int, int, const char*')+'extern "C" { int fn_00a94ce8(int, const char*, int*, int*, int*); int fn_00a95e00(const char*, int*, int*, int*, int*); }\n'
CC='if (id >= 0) { if (!fn_00a94ce8(id, n, a, b, c)) X } else { if (!fn_00a95e00(n, &id, a, b, c)) X } '
O=[]
for fi in ('static inline bool fnd(int& id, const char* n, int* a, int* b, int* c) { if (id >= 0) return fn_00a94ce8(id, n, a, b, c); return fn_00a95e00(n, &id, a, b, c); }\n','static inline int fnd(int* id, const char* n, int* a, int* b, int* c) { if (*id < 0) return fn_00a95e00(n, id, a, b, c); return fn_00a94ce8(*id, n, a, b, c); }\n','static inline int fnd(int* id, const char* n, int* a, int* b, int* c) { if (*id >= 0) return fn_00a94ce8(*id, n, a, b, c); else return fn_00a95e00(n, id, a, b, c); }\n','static inline int fnd(int* id, const char* n, int* a, int* b, int* c) { return *id >= 0 ? fn_00a94ce8(*id, n, a, b, c) : fn_00a95e00(n, id, a, b, c); }\n'):
 cl='fnd(id, n, &a, &b, &c)' if 'int& id' in fi else 'fnd(&id, n, &a, &b, &c)'
 O.append((H+fi,'int a, b, c; if (!%s) { %s return -2; } return stub_00aa150c(a, id, b, c, v, n);'%(cl,e)))
 O.append((H+fi,'int a, b, c; if (%s) return stub_00aa150c(a, id, b, c, v, n); %s return -2;'%(cl,e)))
G('00aa1e24','int id, const char* n, int v','iPKci',O,'int')
H=S9+'static inline int le(int x) { return ((x >> 24) & 0xff) | ((x >> 8) & 0xff00) | ((x << 8) & 0xff0000) | (x << 24); }\nstatic inline u32 lu(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }\nstruct Wv { char z[8]; s8 m_8, m_9; char y[6]; u32 m_16, m_20; }; extern "C" { Wv* fn_00a95398(int, int, int); int fn_00aa5014(int, int, int, int); u32 fn_00a8438c(int); s64 fn_00a84348(int); float fn_00a84314(int); float fn_00a842e0(int); float fn_00a842ac(int); }\n'
O=[]
for l in ('le','lu'):
 O.append('*a = 16; if (s->m_18 >= 0) { Wv* w = fn_00a95398(s->m_18, s->m_20, 0); if (w) { *b = fn_00aa5014(w->m_8, w->m_9, %s(w->m_16), %s(w->m_20)); return; } } *b = fn_00aa5014(s->m_20 >> 16, (u16)s->m_20, 0, 0);'%(l,l))
 O.append('*a = 16; Wv* w; if (s->m_18 >= 0 && (w = fn_00a95398(s->m_18, s->m_20, 0)) != 0) *b = fn_00aa5014(w->m_8, w->m_9, %s(w->m_16), %s(w->m_20)); else *b = fn_00aa5014(s->m_20 >> 16, s->m_20 & 0xffff, 0, 0);'%(l,l))
G('00aa3778','Sn* s, int* a, int* b','P2SnPiS1_',O)
O=[]
for fl in ('u32 f = s->m_12; u32 r = fn_00a8438c(h); f = (f & ~352) | (r & 352);','u32 r = fn_00a8438c(h); u32 f = (s->m_12 & ~352) | (r & 352);','u32 f = s->m_12; u32 r = fn_00a8438c(h); f &= ~352; f |= r & 352;'):
 for c in ('if (r & 64) f |= 2; else f &= ~2; if (r & 4) f &= ~66; if (!(r & 2)) { f &= ~2; f |= 16; }','f |= 2; if (!(r & 64)) f &= ~2; if (r & 4) f &= ~66; if (!(r & 2)) f = (f & ~2) | 16;'):
  O.append('int h = s->m_304; if (h < 0) return; fn_00a92520(); %s %s s->m_12 = f; s64 t = fn_00a84348(h); if (t >= 0) s->m_544 = t; s->m_552 = fn_00a84314(h); s->m_556 = fn_00a842e0(h); s->m_560 = fn_00a842ac(h); fn_00a91634();'%(fl,c))
G('00aa389c','Sn* s','P2Sn',O)
G('00aa389c','Sn* s','P2Sn',[(H.replace('u32 fn_00a8438c','int fn_00a8438c'),o.replace('u32','int')) for o in O])

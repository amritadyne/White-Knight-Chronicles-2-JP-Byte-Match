exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
t=open(S+'/u2/y4.py').read(); exec(t[t.index("S9="):t.index("def go(")])
S9='typedef long long s64; struct Sn { char z[12]; u32 m_12; char z0[2]; s16 m_18; int m_20; char z1[36]; char m_60[228]; u8 m_288, m_289; char z2[14]; int m_304; char z3[232]; int m_540; s64 m_544; float m_552, m_556, m_560; u8 m_564[4]; } __attribute__((aligned(16))); extern "C" { Sn* fn_00a9c84c(int, const char*); void fn_00aa6e64(void*, int, int); void fn_00aa6dcc(void*, int); int fn_00a88508(void*); void fn_00a92520(); void fn_00a91634(); }\n'
B3='static inline bool ck(int i) { if ((u32)i > 3) { %s return false; } return true; }\n'%EE('sgxsnd.c',1996,'out of filter index (%d)','i')
H=DL+S9+B3
e1=EE('sgxsnd.c',2013,'unknown fileter type (%d)\\n','t'); e2=EE('sgxsnd.c',2021,'unknown fileter type (%d)\\n','t')
H=H.replace('fn_00a88508(void*)','fn_00a88508(Sn*)'); O=[]
A='Sn* s = fn_00a9c84c(id, "SetFilterType"); if (!s) return; if (!ck(i)) return; '
for st in ('s->m_564[i] = t; fn_00aa6dcc(s->m_60, i + 26);',):
 O.append(A+'if (fn_00a88508(s)) { if ((u32)t > 127) { %s return; } } else { if ((u32)t > 8) { %s return; } } '%(e1,e2)+st)
 O.append(A+'if (fn_00a88508(s)) { if (t < 0 || t > 127) { %s return; } } else if (t < 0 || t > 8) { %s return; } '%(e1,e2)+st)
G('00aa22cc','int id, int i, int t','iii',O+[(H.replace('u8 m_564','s8 m_564'),o) for o in O])
e=EE('sgxsnd.c',1183,'unknown name (%s)\\n','n')
H=DL+stub('int','stub_00aa150c','int, int, int, int, int, const char*')+'extern "C" { int fn_00a94ce8(int, void*, void*, void*, void*); int fn_00a95e00(void*, int*, void*, void*, void*); }\n'
CC='if (id >= 0) { if (!fn_00a94ce8(id, (void*)n, a, b, c)) X } else { if (!fn_00a95e00((void*)n, &id, a, b, c)) X } '
O=[]
for fi in ('static inline bool fnd(int& id, const char* n, int* a, int* b, int* c) { if (id >= 0) return fn_00a94ce8(id, (void*)n, a, b, c); return fn_00a95e00((void*)n, &id, a, b, c); }\n','static inline int fnd(int* id, const char* n, int* a, int* b, int* c) { if (*id < 0) return fn_00a95e00((void*)n, id, a, b, c); return fn_00a94ce8(*id, (void*)n, a, b, c); }\n','static inline int fnd(int* id, const char* n, int* a, int* b, int* c) { if (*id >= 0) return fn_00a94ce8(*id, (void*)n, a, b, c); else return fn_00a95e00((void*)n, id, a, b, c); }\n','static inline int fnd(int* id, const char* n, int* a, int* b, int* c) { return *id >= 0 ? fn_00a94ce8(*id, (void*)n, a, b, c) : fn_00a95e00((void*)n, id, a, b, c); }\n'):
 cl='fnd(id, n, &a, &b, &c)' if 'int& id' in fi else 'fnd(&id, n, &a, &b, &c)'
 O.append((H+fi,'int a, b, c; if (!%s) { %s return -2; } return stub_00aa150c(a, id, b, c, v, n);'%(cl,e)))
 O.append((H+fi,'int a, b, c; if (%s) return stub_00aa150c(a, id, b, c, v, n); %s return -2;'%(cl,e)))
G('00aa1e24','int id, const char* n, int v','iPKci',O,'int')

O2=[]
for p in ('int','bool'): O2+=[(h,x) for h,x in O]
for c1 in ('if (id >= 0) r = fn_00a94ce8(id, (void*)n, &a, &b, &c); else r = fn_00a95e00((void*)n, &id, &a, &b, &c);',):
  O2+=['int a, b, c, r; '+c1+' if (!r) { %s return -2; } return stub_00aa150c(a, id, b, c, v, n);'%e,'int a, b, c, r; void* q = (void*)n; '+c1.replace('(void*)n','q')+' if (!r) { %s return -2; } return stub_00aa150c(a, id, b, c, v, n);'%e,'int a, b, c, r; void* q = (void*)n; '+c1.replace('(void*)n','q')+' if (!r) { %s return -2; } return stub_00aa150c(a, id, b, c, v, (char*)q);'%e]
H=H.replace('int, const char*) {','int, void*) {'); 
G('00aa1e24','int id, void* n, int v','iPvi',[(h.replace('int, const char*) {','int, void*) {').replace('const char* n','void* n'),x) if isinstance(xx,tuple) else xx for xx in O2 for h,x in [xx if isinstance(xx,tuple) else (H,xx)]],'int')

e=EE('sgxsnd.c',1137,'unknown note (%d,%d,%d)\\n','a','b','c')
H=DL+'extern "C" int fn_00a952ac(int, int, int*);\n'+stub('int','stub_00aa150c','int, int, int, int, int, int')
O=[]
for h in ('static inline int gn(int a, int b) { int n; if (!fn_00a952ac(a, b, &n)) return -1; return n; }\n','static inline int gn(int a, int b) { int n; if (fn_00a952ac(a, b, &n)) return n; return -1; }\n','static inline int gn(int a, int b) { int n; if (!fn_00a952ac(a, b, &n)) return 0; return n; }\n'):
  for x in ('if (gn(a, b) <= 0) { %s return -2; } return stub_00aa150c(1, a, b, c, d, 0);'%e,'if (gn(a, b) > 0) return stub_00aa150c(1, a, b, c, d, 0); %s return -2;'%e): O.append((H+h,x))
G('00aa208c','int a, int b, int c, int d','iiii',O,'int')
H=S9+'static inline int le(int x) { return ((x >> 24) & 0xff) | ((x >> 8) & 0xff00) | ((x << 8) & 0xff0000) | (x << 24); }\nstatic inline u32 lu(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }\nstruct Wv { char z[8]; s8 m_8, m_9; char y[6]; u32 m_16, m_20; }; extern "C" { Wv* fn_00a95398(int, int, int); int fn_00aa5014(int, int, int, int); u32 fn_00a8438c(int); s64 fn_00a84348(int); float fn_00a84314(int); float fn_00a842e0(int); float fn_00a842ac(int); }\n'
O=[]
for l in ('le','lu'):
 O.append('*a = 16; if (s->m_18 >= 0) { Wv* w = fn_00a95398(s->m_18, s->m_20, 0); if (w) { *b = fn_00aa5014(w->m_8, w->m_9, %s(w->m_16), %s(w->m_20)); return; } } *b = fn_00aa5014(s->m_20 >> 16, (u16)s->m_20, 0, 0);'%(l,l))
 O.append('*a = 16; Wv* w; if (s->m_18 >= 0 && (w = fn_00a95398(s->m_18, s->m_20, 0)) != 0) *b = fn_00aa5014(w->m_8, w->m_9, %s(w->m_16), %s(w->m_20)); else *b = fn_00aa5014(s->m_20 >> 16, s->m_20 & 0xffff, 0, 0);'%(l,l))
G('00aa3778','Sn* s, int* a, int* b','P2SnPiS1_',O)

W=bat
O=[]
import itertools
for ty in ('int','u32'):
  A={'a':'((x >> 24) & 0xff)' if ty=='int' else '(x >> 24)','b':'((x >> 8) & 0xff00)','c':'((x << 8) & 0xff0000)','d':'(x << 24)'}
  for p in itertools.permutations('abcd'):
    O.append((H.replace('static inline int le(int x) {','static inline int l0(int x) {')+'static inline int le(%s x) { return %s; }\n'%(ty,' | '.join(A[c] for c in p)),'*a = 16; if (s->m_18 >= 0) { Wv* w = fn_00a95398(s->m_18, s->m_20, 0); if (w) { *b = fn_00aa5014(w->m_8, w->m_9, le(w->m_16), le(w->m_20)); return; } } *b = fn_00aa5014(s->m_20 >> 16, (u16)s->m_20, 0, 0);'))
G('00aa3778','Sn* s, int* a, int* b','P2SnPiS1_',O,w=1200)

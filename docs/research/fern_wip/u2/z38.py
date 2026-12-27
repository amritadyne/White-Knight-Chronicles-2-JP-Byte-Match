exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
t=open(S+'/u2/z36.py').read(); i=t.index("H='''struct Sq; struct Fl"); exec(t[i:t.index("O=[]",i)])
O=[]
A2=['static inline s16 q2(%s v) { return ((v >> 8) & 0xff) | (v << 8); }\n','static inline s16 q2(%s v) { return (v << 8) | ((v >> 8) & 0xff); }\n','static inline s16 q2(%s v) { return (v << 8) | (v >> 8); }\n']
A4=['static inline %s q4(%s v) { return (v << 24) | ((v << 8) & 0xff0000) | ((v >> 8) & 0xff00) | (v >> 24); }\n','static inline %s q4(%s v) { return (v << 24) | ((v << 8) & 0xff0000) | (v >> 24) | ((v >> 8) & 0xff00); }\n','static inline %s q4(%s v) { return (v << 24) | ((v << 8) & 0xff0000) | ((v >> 24) & 0xff) | ((v >> 8) & 0xff00); }\n','static inline %s q4(%s v) { return ((v >> 24) & 0xff) | ((v >> 8) & 0xff00) | ((v << 8) & 0xff0000) | (v << 24); }\n','static inline %s q4(%s v) { return ((v & 0xff) << 24) | ((v & 0xff00) << 8) | ((v >> 24) & 0xff) | ((v & 0xff0000) >> 8); }\n','static inline %s q4(%s v) { return (((v & 0xff) << 24) | ((v & 0xff00) << 8)) | (((v >> 24) & 0xff) | ((v >> 8) & 0xff00)); }\n']
for a2 in A2:
 for t2 in ('u16','int','u32','s16'):
  for a4 in A4:
   for t4 in ('u32','int'):
     st='v->m_20 = f; v->m_68 = q4(f->m_16); v->m_24 = b; v->m_30 = k; v->m_32 = n; v->m_72 = v->m_64 = f->m_20;'
     O.append((H+a2%t2+a4%(t4,t4),'int a = e->m_4, b = e->m_8, k = e->m_12, n = e->m_16; fn_00a98008(s, a); if (!fn_00a94c78(b)) return; Fl* f = fn_00a95188(b, k, n); if (f) { Vo* v = fn_00a98a38(s, a, 0, q2(f->m_8), q2(f->m_10)); if (v) { %s return; } } if (b >= 0) fn_00a94c20(b);'%st))
G('00a9a128','Sq* s, const Ev* e','P2SqPK2Ev',O,w=1200)
sc,D=bat.score('00a9a128',['#include "wkc2.h"\n'+h+'void f(Sq* s, const Ev* e) { %s }\n// as ._Z1fP2SqPK2Ev 00a9a128\n'%b for h,b in O]); print(sc)
H='struct Rg { int k, a, b; }; struct Vv { char z[17]; s8 m_17; char z1[72]; s16 m_90, z2, m_94; int m_96; char z3[152]; Rg m_252[8]; s16 m_348, z4, m_352; };\nstatic inline int mx(int a, int b) { return a > b ? a : b; } static inline int mn(int a, int b) { return a < b ? a : b; }\n'
O=[]
for c in ('if (k != 3) { if (v->m_17 < 3) { int o = 256; a += o; b += o; } else { int o = 637; a += o; b += o; } }','if (k != 3) { int o; if (v->m_17 < 3) o = 256; else o = 637; a += o; b += o; }','if (k != 3) { int o = 256; if (v->m_17 > 2) o = 637; a += o; b += o; }','int o; if (k != 3) { if (v->m_17 <= 2) { o = 256; a += 256; } else { o = 637; a += 637; } b += o; }'):
 for c1 in ('if (a < 0) a = 0; if (b < 0) b = 0;','int l; if (a < 0) { a = 0; l = 0; } if (b < 0) b = 0;','{ int q; if (a >= 0) q = a; else q = 0; a = q; } if (b < 0) b = 0;','a = a > 0 ? a : 0; if (b < 0) b = 0;','if (a <= -1) a = 0; if (b < 0) b = 0;','if (!(a >= 0)) a = 0; b &= ~(b >> 31);','if (b < 0) b = 0; a = a > 0 ? a : 0;','a = mx(a, 0); if (b < 0) b = 0;','a = a >= 0 ? a : 0; b = b >= 0 ? b : 0;','a = mx(a, 0); b = mx(b, 0);','{ int q = 0; if (a > -1) q = a; a = q; } if (b < 0) b = 0;','if (a < 0) goto z; y: if (b < 0) b = 0; goto x; z: a = 0; goto y; x:','if (__builtin_expect(a < 0, 0)) a = 0; if (b < 0) b = 0;'):
  for c2 in ('if (a > l_) a = l_; if (b > l_) b = l_;','a = a > l_ ? l_ : a; b = b > l_ ? l_ : b;','if (l_ < a) a = l_; if (l_ < b) b = l_;','a = mn(a, l_); b = mn(b, l_);'):
   for t_ in ('if (a < b) { Rg* r = &v->m_252[v->m_348++]; r->k = k; r->a = a; r->b = b; v->m_352++; return 1; } return 0;','if (a < b) { int i = v->m_348; Rg* r = &v->m_252[i]; r->b = b; r->k = k; r->a = a; v->m_352++; v->m_348++; return 1; } return 0;'):
    O.append((H,c+' '+c1+' if (v->m_96 > 0) { int l_ = v->m_96 / v->m_90 * v->m_94; '+c2+' } '+t_))
G('00a8833c','Vv* v, int k, int a, int b','P2Vviii',O,'int',w=1200)
sc,D=bat.score('00a8833c',['#include "wkc2.h"\n'+h+'int f(Vv* v, int k, int a, int b) { %s }\n// as ._Z1fP2Vviii 00a8833c\n'%b for h,b in O]); print(sc)

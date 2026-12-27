import os
s=open(os.environ['S']+'/u2/zr9.py').read(); exec(s[:s.index("O=[]")])
F+='static inline u64 F6(const Pp& p) { return *(const volatile u64*)&p; }\n'
O=[]
for gd in ('Gs g_01531688_ = {1};','extern "C" { extern Gs g_01531688_; }'):
 h=F+'struct Pr { u32 a, b; }; struct E32 { u8 m_0; Pr m_4; u32 m_12; Pr m_16, m_24; }; struct Gs { char z[1932]; E32 m_1932[256]; }; %s\nextern "C" { int fn_00a3ce2c(u64); int fn_00a3ce74(u64, u64); void fn_00a43fc8(Pr*, Pr*); }\n'%gd
 for y in ('F6',):
  T='if (fn_00a3ce74(((u64)e->m_4.a << 32) | e->m_4.b, %s(k)) && e->m_0 == 2 && (u16)(id ^ e->m_12) == 0) { fn_00a43fc8(&e->m_16, &e->m_24); e->m_0 = 3; return; }'%y
  T2=T.replace('e->','g_01531688_.m_1932[i].')
  for lp in ('for (int i = 0; i < 256; i++) { E32* e = &g_01531688_.m_1932[i]; '+T+' }','for (int i = 0; i < 256; i++) { '+T2+' }','E32* e = g_01531688_.m_1932; E32* l = e + 255; for (;; e++) { '+T+' if (l == e) break; }','E32* e = g_01531688_.m_1932; E32* l = e + 256; do { '+T+' e++; } while (l != e);','int i = 0; do { E32* e = &g_01531688_.m_1932[i]; '+T+' i++; } while (i < 256);','E32* a = g_01531688_.m_1932; for (int i = 0; i < 256; i++) { E32* e = &a[i]; '+T+' }','for (int i = 0; i < 256; i++) { E32& r = g_01531688_.m_1932[i]; E32* e = &r; '+T+' }','for (int i = 0; i != 256; i++) { E32* e = g_01531688_.m_1932 + i; '+T+' }'):
    O.append((h,'if (fn_00a3ce2c(F2(k))) return; '+lp))
A('00a331e0','Pp k, u32 id','2Ppj',O,'void',1300)
import bat
for k in (2,3,10):
 a,b=O[k]; src='#include "wkc2.h"\n'+a+'void f(Pp k, u32 id) { '+b+' }\n// as ._Z1f2Ppj 00a331e0\n'
 r,D=bat.score('00a331e0',[src],fl=['-O2']); print(k,r); bat.show('00a331e0',D[0],1500)

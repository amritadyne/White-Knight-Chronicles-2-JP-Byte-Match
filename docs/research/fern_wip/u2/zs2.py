import os
s=open(os.environ['S']+'/u2/zs1.py').read(); s0=open(os.environ['S']+'/u2/zr9.py').read(); exec(s0[:s0.index("O=[]")])
F+='static inline u64 F6(const Pp& p) { return *(const volatile u64*)&p; }\nstatic inline u64 F7(const Pp& p) { u64 v; __asm__("" : "=r"(v) : "0"(*(const u64*)&p)); return v; }\n'
O=[]
for gd in ('extern "C" { extern Gs g_01531688_; }','Gs g_01531688_ = {1};'):
 h=F+'struct Pr { u32 a, b; }; struct E32 { u8 m_0; Pr m_4; u32 m_12; Pr m_16, m_24; }; struct Gs { char z[1932]; E32 m_1932[256]; }; %s\nextern "C" { int fn_00a3ce2c(u64); int fn_00a3ce74(u64, u64); void fn_00a43fc8(Pr*, Pr*); }\n'%gd
 h+='static inline int in(E32* e, Pp& k, u32 id) { if (fn_00a3ce74(e->m_4.b | ((u64)e->m_4.a << 32), *(volatile u64*)&k) && e->m_0 == 2 && (u16)(id ^ e->m_12) == 0) { fn_00a43fc8(&e->m_16, &e->m_24); e->m_0 = 3; return 1; } return 0; }\n'
 T='if (fn_00a3ce74(e->m_4.b | ((u64)e->m_4.a << 32), *(volatile u64*)&k) && e->m_0 == 2 && (u16)(id ^ e->m_12) == 0) { fn_00a43fc8(&e->m_16, &e->m_24); e->m_0 = 3; return; }'
 for lp in ('E32* e = g_01531688_.m_1932; for (int i = 0; i < 256; i++, e++) if (in(e, k, id)) return;',
  'E32* p = g_01531688_.m_1932; for (int i = 0; i < 256; i++, p++) { E32* e = (E32*)(u32)p; '+T+' }',
  'for (int i = 0; i < 256; i++) if (in(&g_01531688_.m_1932[i], k, id)) return;',
  'for (int i = 0; i < 256; i++) { E32* e = (E32*)(u32)&g_01531688_.m_1932[i]; '+T+' }',
  'u32 p = (u32)g_01531688_.m_1932; for (int i = 0; i < 256; i++, p += 32) { E32* e = (E32*)p; '+T+' }',
  'E32* p = g_01531688_.m_1932; E32* l = p + 255; for (;; p++) { E32* e = (E32*)(u32)p; '+T+' if (l == p) return; }',
  'int i = 0; E32* e = g_01531688_.m_1932; do { '+T+' e++; } while (++i < 256);'):
    O.append((h,'if (fn_00a3ce2c(F2(k))) return; '+lp))
A('00a331e0','Pp k, u32 id','2Ppj',O,'void',1100)

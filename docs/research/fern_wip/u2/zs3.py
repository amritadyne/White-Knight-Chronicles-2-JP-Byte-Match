import os
s0=open(os.environ['S']+'/u2/zr9.py').read(); exec(s0[:s0.index("O=[]")])
O=[]
for gd in ('Gs g_01531688_ = {1};',):
 h=F+'struct Pr { u32 a, b; }; struct E32 { u8 m_0; Pr m_4; u32 m_12; Pr m_16, m_24; }; struct Gs { char z[1932]; E32 m_1932[256]; }; %s\nextern "C" { int fn_00a3ce2c(u64); int fn_00a3ce74(u64, u64); void fn_00a43fc8(Pr*, Pr*); }\n'%gd
 for x in ('F2(k)','F5(k)','*(volatile u64*)&k'):
  for y in ('F2(k)','F5(k)','*(volatile u64*)&k'):
   T='if (fn_00a3ce74(e->m_4.b | ((u64)e->m_4.a << 32), %s) && e->m_0 == 2 && (u16)(id ^ e->m_12) == 0) { fn_00a43fc8(&e->m_16, &e->m_24); e->m_0 = 3; return; }'%y
   lp='u32 p = (u32)g_01531688_.m_1932; for (int i = 0; i < 256; i++, p += 32) { E32* e = (E32*)p; '+T+' }'
   O.append((h,'if (fn_00a3ce2c(%s)) return; '%x+lp)); O.append((h,'if (!fn_00a3ce2c(%s)) { '%x+lp+' }'))
A('00a331e0','Pp k, u32 id','2Ppj',O,'void',1100)

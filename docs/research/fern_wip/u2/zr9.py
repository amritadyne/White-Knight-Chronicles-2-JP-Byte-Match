exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
F='struct Pp { int a, b; }; typedef u64 __attribute__((may_alias)) ua; static inline u64 F2(const Pp& p) { return *(const u64*)&p; }\nstatic inline u64 F5(const Pp& p) { return *(const ua*)&p; }\n'
O=[]
for gd in ('Gs g_01531688_ = {1};','extern "C" { extern Gs g_01531688_; }'):
 h=F+'struct Pr { u32 a, b; }; struct E32 { u8 m_0; Pr m_4; u32 m_12; Pr m_16, m_24; }; struct Gs { char z[1932]; E32 m_1932[256]; }; %s\nextern "C" { int fn_00a3ce2c(u64); int fn_00a3ce74(u64, u64); void fn_00a43fc8(Pr*, Pr*); }\n'%gd
 for x,y in (('F2','F5'),('F5','F2')):
  for lp in ('for (int i = 0; i < 256; i++) { E32* e = &g_01531688_.m_1932[i];','E32* e = g_01531688_.m_1932; for (int i = 0; i < 256; i++, e++) {','for (E32* e = g_01531688_.m_1932; e != g_01531688_.m_1932 + 256; e++) {','for (E32* e = g_01531688_.m_1932; e < g_01531688_.m_1932 + 256; e++) {'):
   for k in ('((u64)e->m_4.a << 32) | e->m_4.b','e->m_4.b | ((u64)e->m_4.a << 32)'):
    O.append((h,'if (fn_00a3ce2c(%s(k))) return; %s if (fn_00a3ce74(%s, %s(k)) && e->m_0 == 2 && (u16)(id ^ e->m_12) == 0) { fn_00a43fc8(&e->m_16, &e->m_24); e->m_0 = 3; return; } }'%(x,lp,k,y)))
A('00a331e0','Pp k, u32 id','2Ppj',O,'void',1100)

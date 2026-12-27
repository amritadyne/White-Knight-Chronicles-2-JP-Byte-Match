import os
s1=open(os.environ['S']+'/u2/zq1.py').read(); exec(s1[:s1.index("# 332d8")])
exec(s1[s1.index("h='struct Cx { char z[1092]"):s1.index("O=[]\nfor ct in")])
F='struct Pp { int a, b; }; typedef u64 __attribute__((may_alias)) ua; static inline u64 F2(const Pp& p) { return *(const u64*)&p; }\nstatic inline u64 F5(const Pp& p) { return *(const ua*)&p; }\n'
O=[]
for ct in ('u32','int'):
 for ag in ('u32','u8'):
  for y in ('F2','F5'):
   for ini in ('Pp i; i.a = m->m_4; i.b = m->m_8;','Pp i = { m->m_4, m->m_8 };','Pp i = *(const Pp*)&m->m_4;'):
    for e in ('stub_00a37828(c, m->m_1, %s(i), g_014313c0_->m_20 ? g_014313c0_->m_20 : p); return 76;','int q = g_014313c0_->m_20; stub_00a37828(c, m->m_1, %s(i), q ? q : p); return 76;'):
     h2=F+h.replace('int m_216','%s m_216'%ct).replace('int m_20;','%s m_20;'%ct)+stub('void','stub_00a37828','Cx*, %s, u64, %s'%(ag,ct))
     O.append((h2,'int p = 0; if (!c) return -1; %s if (g_01531668_) p = g_01531668_->m_216; if (c->m_1092 != 2 && g_01534420_) g_01534420_->m_24(c->m_1096 & 0x3fffffff, m->m_1, 1536, m->m_12); %s'%(ini,e%y)))
A('00a38cd0','Cx* c, int, int, const Mg* m','P2CxiiPK2Mg',O,'int',1100)

import os
s=open(os.environ['S']+'/u2/zq1.py').read(); exec(s[:s.index("# 332d8")])
exec(s[s.index("h='struct Pt"):s.index("# 31e14")].replace("A('00a332d8'","0 and A('00a332d8'"))
F='struct Pp { int a, b; }; typedef u64 __attribute__((may_alias)) ua; static inline u64 F2(const Pp& p) { return *(const u64*)&p; }\nstatic inline u64 F5(const Pp& p) { return *(const ua*)&p; }\n'
O2=[]
for a,b in O:
 for x,y in (('F2','F5'),('F5','F2')):
  b1=b.replace('stub_00a3ce2c(id)','stub_00a3ce2c(%s(id))'%x).replace('0, id, p','0, %s(id), p'%y)
  for e in (0,1,2):
   b2=b1 if e==0 else b1.replace('b->m_0[b->m_68].a = (u32)hd; b->m_0[b->m_68].b = 2; b->m_64 += 2; b->m_68++;','ad(b, (u32)hd, 2);').replace('int i = b->m_68; b->m_0[i].a = (u32)hd; b->m_0[i].b = 2; b->m_64 += 2; b->m_68++;','ad(b, (u32)hd, 2);')
   if e==2: b2=b2.replace('b->m_68--; b->m_64 -= b->m_0[b->m_68].b;','rm(b);')
   h2=F+a+'static inline void ad(Bf* b, u32 p, u32 n) { if (b->m_68 < 8) { b->m_0[b->m_68].a = p; b->m_0[b->m_68].b = n; b->m_64 += n; b->m_68++; } }\nstatic inline void rm(Bf* b) { b->m_68--; b->m_64 -= b->m_0[b->m_68].b; }\n'
   O2.append((h2,b2))
A('00a332d8','Pp id, u32 p, u32 t, u32 k, Bf* b','2PpjjjP2Bf',O2,'u32',900)

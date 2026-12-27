import os
s1=open(os.environ['S']+'/u2/zq1.py').read(); exec(s1[:s1.index("# 332d8")])
exec(s1[s1.index("h='struct Cx { char z[1092]"):s1.index("O=[]\nfor ct in")])
F='struct Pp { int a, b; }; typedef u64 __attribute__((may_alias)) ua; static inline u64 F2(const Pp& p) { return *(const u64*)&p; }\nstatic inline u64 F5(const Pp& p) { return *(const ua*)&p; }\n'
O=[]
for ct in ('u32',):
 for ag in ('u32','u8'):
  for y in ('F2',):
   for ini in ('Pp i; __builtin_memcpy(&i, &m->m_4, 8);','Pp i; __builtin_memcpy(&i.a, &m->m_4, 4); __builtin_memcpy(&i.b, &m->m_8, 4);','Pp i; i.a = m->m_4; *(volatile int*)&i.b = m->m_8;'):
    for pre in ('Cx* c = (Cx*)c0; const Mg* m = (const Mg*)m0; int p = 0; if (!c) return -1;','int p = 0; if (!c0) return -1; Cx* c = (Cx*)c0; const Mg* m = (const Mg*)m0;','if (!c0) return -1; Cx* c = (Cx*)c0; int p = 0; const Mg* m = (const Mg*)m0;'):
     for e in ('int q = g_014313c0_->m_20; stub_00a37828(c, m->m_1, %s(i), q ? q : p); return 76;',):
      h2=F+h.replace('int m_216','%s m_216'%ct).replace('int m_20;','%s m_20;'%ct)+stub('void','stub_00a37828','Cx*, %s, u64, %s'%(ag,ct))
      O.append((h2,'%s %s if (g_01531668_) p = g_01531668_->m_216; if (c->m_1092 != 2 && g_01534420_) g_01534420_->m_24(c->m_1096 & 0x3fffffff, m->m_1, 1536, m->m_12); %s'%(pre,ini,e%y)))
A('00a38cd0','void* c0, int, int, const void* m0','PviiPKv',O,'int',1100)

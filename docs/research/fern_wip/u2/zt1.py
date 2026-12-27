import os
s1=open(os.environ['S']+'/u2/zq1.py').read(); exec(s1[:s1.index("# 332d8")])
exec(s1[s1.index("h='struct Cx { char z[1092]"):s1.index("O=[]\nfor ct in")])
F='struct Pp { int a, b; }; struct __attribute__((may_alias)) Pw { int a, b; }; typedef u64 __attribute__((may_alias)) ua; static inline u64 F2(const Pp& p) { return *(const u64*)&p; }\nstatic inline u64 F5(const Pp& p) { return *(const ua*)&p; }\n'
O=[]
for ini in ('__builtin_memcpy(&i.a, &m->m_4, 4); __builtin_memcpy(&i.b, &m->m_8, 4);','i.a = m->m_4; __asm__("" : "=m"(i) : "m"(i)); i.b = m->m_8;','((Pw*)&i)->a = m->m_4; ((Pw*)&i)->b = m->m_8;','((float*)&i)[0] = *(const float*)&m->m_4; i.b = m->m_8;'):
 for rt,ag in (('void','u32'),('void*','u8')):
  for pre in ('int p = 0; if (!c0) return -1; Cx* c = (Cx*)c0;','Cx* c = (Cx*)c0; int p = 0; if (!c0) return -1;','int p = 0; if (!c0) return -1; const Cx* c = c0;'):
   for e in ('u32 q = g_014313c0_->m_20; if (!q) q = p; stub_00a37828(c0, m->m_1, F2(i), q); return 76;','stub_00a37828(c0, m->m_1, F2(i), g_014313c0_->m_20 ? g_014313c0_->m_20 : p); return 76;'):
    h2=F+h.replace('int m_216','u32 m_216').replace('int m_20;','u32 m_20;')+stub(rt,'stub_00a37828','void*, %s, u64, %s'%(ag,'u32'))
    pp=pre if 'const Cx' in pre else pre
    O.append((h2,'%s Pp i; %s if (g_01531668_) p = g_01531668_->m_216; if (c->m_1092 != 2 && g_01534420_) g_01534420_->m_24(c->m_1096 & 0x3fffffff, m->m_1, 1536, m->m_12); %s'%(pp,ini,e)))
O=[(a,b.replace('&m->m_4','(const char*)m0 + 4').replace('&m->m_8','(const char*)m0 + 8').replace('int p = 0;','const Mg* m = (const Mg*)m0; int p = 0;')) for a,b in O]
A('00a38cd0','Cx* c0, int, int, const void* m0','P2CxiiPKv',O,'int',1100)

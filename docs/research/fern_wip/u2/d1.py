exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
O=[]
for fa in ('int m_8; int m_12; char z1[440]; int m_456;','volatile int m_8; int m_12; char z1[440]; volatile int m_456;'):
 W='struct Rc { char m_0[4]; s8 m_4; char z[67]; }; struct Pr { s16 a[8]; u16 m_16, m_18; s16 m_20, m_22, m_24; }; struct Gv { int z0[2]; %s }; extern "C" { extern Gv g_01534ce0_; } struct Ot { int m_0; float m_4[8]; float m_36, m_40, m_44, m_48, m_52; }; static inline Rc* rc(int i) { return &((Rc*)g_01534ce0_.m_8)[i]; } static inline Pr* pr(int i) { return &((Pr*)g_01534ce0_.m_456)[i]; }\n'%fa
 for lo in ('if (a < 0) a = 0;',):
  for hi in ('int e = g_01534ce0_.m_12 - 1; if (e > b) e = b;','int e = mn(g_01534ce0_.m_12 - 1, b);'):
   for nn in ('int n = 0; if (a <= e) { n = e - a + 1; ','if (a > e) return 0; int n = e - a + 1; ','int n = 0; if (a <= e) n = e - a + 1; '):
    for lp in ('for (int i = 0; i < n; i++, o++) { const Rc* r = rc(a + i); const Pr* p = pr(a + i); B }','for (int i = 0; i < n; i++) { const Rc* r = rc(a + i); const Pr* p = pr(a + i); Ot* o = &q[i]; B }','for (int i = 0; i < n; i++) { const Rc* r = rc(a + i); const Pr* p = pr(a + i); BQ }','for (int i = 0; i < n; i++) { int k = a + i; const Rc* r = rc(k); const Pr* p = pr(k); Ot* o = q + i; B }'):
     for z0 in ('for (int j = 0; j < 8; j++) o->m_4[j] = 0; o->m_36 = 0; o->m_40 = 0;','for (int j = 0; j < 8; j++) ((int*)o->m_4)[j] = 0; *(int*)&o->m_36 = 0; *(int*)&o->m_40 = 0;'):
      for od in ('o->m_40 = p->m_16 / 32768.0f; o->m_36 = p->m_18 / 32768.0f;','o->m_36 = p->m_18 / 32768.0f; o->m_40 = p->m_16 / 32768.0f;'):
       for t in ('r->m_4 & 2','o->m_0 & 2'):
        B='o->m_0 = r->m_4; if (%s) { for (int j = 0; j < 8; j++) o->m_4[j] = p->a[j] / 4096.0f; '%t+od+' } else { '+z0+' } o->m_44 = p->m_20 / 4096.0f; o->m_48 = p->m_22 / 4096.0f; o->m_52 = p->m_24 / 4096.0f;'
        O.append((W+'static inline int mn(int a, int b) { return a > b ? b : a; }\n',lo+' '+hi+' '+nn+('Ot* o = q; ' if 'o++' in lp else '')+lp.replace('BQ }',B.replace('o->','q[i].')+' }').replace('B }',B+' }')+(' }' if nn.endswith('{ n = e - a + 1; ') else '')+' return n;'))
G('00a88e18','int a, int b, Ot* q','iiP2Ot',O,'int',w=1600)

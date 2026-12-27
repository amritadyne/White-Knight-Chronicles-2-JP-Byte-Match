exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
O=[]
L='static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }\n'
L2='static inline int le(int x) { return (x << 24) | ((x << 8) & 0xff0000) | (((u32)x >> 8) & 0xff00) | ((u32)x >> 24); }\n'
for l in (L,L2):
 for rp in ('static inline char* rp(int o, char* b) { return o ? b + le(o) : 0; }\n','static inline char* rp(int o, char* b) { if (o) return b + le(o); return 0; }\n','static inline char* rp(int o, char* b) { if (!o) return 0; return b + le(o); }\n'):
  for sp in ('e->m_4 ? b + le(e->m_4) : ""','rs(e->m_4, b)'):
   for tr in ('void','int'):
    h=l+rp+'struct Cr { int m_0, m_4, m_8, m_12, m_16, m_20, m_24, m_28; }; struct Ct { char z[20]; char* m_20; char y[88]; char* m_112; int m_116; }; struct Ho { char* m_0; int m_4, m_8; char *m_12, *m_16; };\nstatic inline const char* rs(int o, char* b) { if (o) return b + le(o); return ""; }\nextern "C" { %s fn_00a96130(Ho*); int fn_00bc97a0(const char*, const char*) __attribute__((pure)); }\n'%tr
    for er in ('int i = 0, j = 0; for (;;) { if (i >= c->m_116) { if (++j > 0) break; i = 0; continue; } Cr* e = &r[i]; Q i++; }','int i = 0, j = 0; while (j <= 0) { if (i >= c->m_116) { j++; i = 0; continue; } Cr* e = &r[i]; Q i++; }','int i = 0; int j = 0; do { while (i < c->m_116) { Cr* e = &r[i]; Q i++; } i = 0; j++; } while (j <= 0);','int j = 0; do { for (int i = 0; i < c->m_116; i++) { Cr* e = &r[i]; Q } j++; } while (j <= 0);','int i = 0, j = 0; for (;;) { if (c->m_116 <= i) { j++; if (j > 0) break; i = 0; } else { Cr* e = &r[i]; Q i++; } }','for (int j = 0; j <= 0; j++) { int i = 0; while (1) { if (i >= c->m_116) break; Cr* e = &r[i]; Q i++; } }','int i = 0, j = 0; l: if (i >= c->m_116) { j++; if (j > 0) goto x; i = 0; goto l; } { Cr* e = &r[i]; Q } i++; goto l; x:;'):
     for q in ('int t = le(e->m_8); if (t == j) { char* b = c->m_20; const char* s = SP; if (fn_00bc97a0(s, n) == 0 && t == 0) { o->m_0 = b; o->m_4 = le(e->m_12); o->m_8 = le(e->m_20); o->m_12 = rp(e->m_24, c->m_20); o->m_16 = rp(e->m_28, c->m_20); k++; } }',
      'int t = le(e->m_8); if (t != j) continue; char* b = c->m_20; const char* s = SP; if (fn_00bc97a0(s, n)) continue; switch (t) { case 0: o->m_0 = b; o->m_4 = le(e->m_12); o->m_8 = le(e->m_20); o->m_12 = rp(e->m_24, c->m_20); o->m_16 = rp(e->m_28, c->m_20); k++; }',
      'int t = le(e->m_8); if (t == j) { char* b = c->m_20; const char* s = SP; if (fn_00bc97a0(s, n) == 0 && t == 0) { char* d = c->m_20; o->m_0 = b; o->m_4 = le(e->m_12); o->m_8 = le(e->m_20); o->m_12 = rp(e->m_24, d); o->m_16 = rp(e->m_28, d); k++; } }',
      'int t = le(e->m_8); if (t == j) { char* b = c->m_20; const char* s = SP; if (fn_00bc97a0(s, n) == 0 && t == 0) { o->m_0 = b; char* d = c->m_20; o->m_4 = le(e->m_12); o->m_8 = le(e->m_20); o->m_12 = rp(e->m_24, d); o->m_16 = rp(e->m_28, d); k++; } }'):
      if 'continue' in q: continue
      lp='Cr* r = (Cr*)(c->m_112 + 8); '+er.replace('Q',q).replace('SP',sp)
      O.append((h,'fn_00a96130(o); int k = 0; if (c->m_112) { '+lp+' } return k;'))
G('00a9614c','Ho* o, Ct* c, const char* n','P2HoP2CtPKc',O,'int',w=1900)

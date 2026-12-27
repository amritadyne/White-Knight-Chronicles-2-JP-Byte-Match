exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
O=[]
GA='static inline s64 ga(const u16& a, const u16& b, const u16& c) { return (b << 16) | ((s64)c << 32) | a; }\nstatic inline void st(u16& a, u16& b, u16& c, s64 m) { a = m; b = m >> 16; c = m >> 32; }\n'
BT=['static inline int bt(const u16& a, const u16& b, const u16& c, int i) { return (ga(a, b, c) >> i) & 1; }\n','static inline bool bt(const u16& a, const u16& b, const u16& c, int i) { return (ga(a, b, c) >> i) & 1; }\n','static inline int bt(const u16& a, const u16& b, const u16& c, int i) { return (int)(ga(a, b, c) >> i) & 1; }\n']
OR=['static inline void orr(u16& a, u16& b, u16& c, s64 q) { st(a, b, c, ga(a, b, c) | q); }\n','static inline void orr(u16& a, u16& b, u16& c, s64 q) { st(a, b, c, (b << 16 | q) | ((s64)c << 32 | a)); }\n','static inline void orr(u16& a, u16& b, u16& c, s64 q) { st(a, b, c, (b << 16) | q | ((s64)c << 32) | a); }\n','static inline void orr(u16& a, u16& b, u16& c, s64 q) { s64 m = q | (b << 16); m |= ((s64)c << 32) | a; st(a, b, c, m); }\n']
for t in BT:
 for o in OR:
  for A,B,p in (('k[0], k[1], k[2]','k[3], k[4], k[5]','u16* k = (u16*)a; '),('k->a, k->b, k->c','k->d, k->e, k->f','K6* k = (K6*)a; ')):
   for c in ('if (R1) { a[i] = v; return; } if (!(R2)) return; if (TT && a[i] == v) return; a[i] = v; s64 q = (s64)1 << i; orr(AA, q); orr(BB, q);','if (R1) { a[i] = v; return; } if (!(R2)) return; s64 q = (s64)1 << i; if (TT && a[i] == v) return; a[i] = v; orr(AA, q); orr(BB, q);','if (R1) { a[i] = v; return; } if (R2) { if (!TT || a[i] != v) { a[i] = v; orr(AA, (s64)1 << i); orr(BB, (s64)1 << i); } }'):
    for tt in ('bt(BB, i)','((int)(ga(BB) >> i) & 1)'):
     O.append((GA+t+o+'struct K6 { u16 a, b, c, d, e, f; };\n',p+c.replace('TT',tt).replace('R1','(u32)(i - 38) <= 23').replace('R2','(u32)(i - 6) <= 31').replace('AA',A).replace('BB',B)))
G('00a83318','s16* a, int i, int v','Psii',O,w=1000)

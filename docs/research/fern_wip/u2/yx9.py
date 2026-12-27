exec(open(__import__('os').environ['S']+'/u2/yx6.py').read().split("O=[]\nfor m in MA:")[0])
O=[]
FO='for (int i = 6; i < 38; i++) if ((k >> i) & 1) ((s16*)d)[i] = ((s16*)q)[i];'
for m in MA[2:10:2]+MA[3:10:2]:
  IN='static inline void s0(Rg* t, s64 m) { OM(t, 0, m) }\nstatic inline void s6(Rg* t, s64 m) { OM(t, 6, m) }\nstatic inline s64 g0(const Rg* t) { return GM(t, 0); }\nstatic inline s64 g6(const Rg* t) { return GM(t, 6); }\nstatic inline void w6(Rg* t, s64 v) { u16* p = (u16*)t; p[3] = v; p[4] = v >> 16; p[5] = v >> 32; }\n'
  O.append((rg+m+IN,'s64 k = g6(q); if (k) { %s s6(d, k); } s64 k2 = GM(q, 0); OM(d, 0, k2);'%FO))
  O.append((rg+m+IN,'s64 k = GM(q, 6); if (k) { %s w6(d, k | g6(d)); } s64 k2 = GM(q, 0); OM(d, 0, k2);'%FO))
  O.append((rg+m+IN,'s64 k = GM(q, 6); if (k) { %s w6(d, g6(d) | k); } s0(d, g0(q));'%FO))
  O.append((rg+m+IN,'s64 k = GM(q, 6); if (k) { %s k |= g6(d); w6(d, k); } s64 k2 = GM(q, 0); OM(d, 0, k2);'%FO))
  O.append((rg+m+IN,'s64 k = GM(q, 6); if (k) { %s k = g6(d) | k; w6(d, k); } s64 k2 = GM(q, 0); OM(d, 0, k2);'%FO))
  O.append((rg+m+IN,'s64 k = GM(q, 6); if (k) { s64 e = k; %s OM(d, 6, e); } s64 k2 = GM(q, 0); OM(d, 0, k2);'%FO))
A('00aa7214','Rg* d, Rg* q','P2RgS0_',O,'void',900)

import nm3,re; from nm3 import *
H0=H
F.clear(); P=[]
LK='volatile u32* p = &q->w2632; u32 v; do { v = __lwarx(p); n = __cntlzw((u16)~v) - 16; m = n < 16 ? 1 << (15 - n) : 0; } while (!__stwcx(p, (u16)(v | m)));'
M='e->w256 = (u32)q->slots[n]; e->w260 = (u32)q->w2688; e->h264 = m; __lwsync(); q->tab[n] = e; { W4 w; do { w.v = __ldarx(&q->st); w.s.b |= m; w.s.c = 0; } while (!__stdcx(&q->st, w.v)); }'
AL='static inline u32 al(Q* q, u16* o) { u32 n; u16 m; %s *o = m; return n; }\n'%LK
AL2='static inline int al(Q* q, u32* o, u16* o2) { u32 n; u16 m; %s if (n == 16) return X; *o = n; *o2 = m; return 0; }\n'%LK
HAS='static inline bool has(Q* q, E* e) { for (int i = 0; i < 16; i++) if (q->tab[i] == e) return true; return false; }\n'
HAS2='static inline int has(Q* q, E* e) { for (int i = 0; i < 16; i++) if (q->tab[i] == e) return X; return 0; }\n'
lpz=['for (int i = 0; i < 16; i++) if (q->tab[i] == e) return X;','for (int i = 0; i < 16; i++) if (q->tab[i] == e) goto err;','if (has(q, e)) return X;','int r = has(q, e); if (r) return r;','if (has2(q, e)) return X;','u32 i; for (i = 0; i < 16; i++) if (q->tab[i] == e) break; if (i != 16) return X;']
als=['u32 n; u16 m; { %s } if (n == 16) return X;'%LK,'u32 n; u16 m; { %s } if (n == 16) goto err;'%LK,'u16 m; u32 n = al(q, &m); if (n == 16) return X;','u32 n; u16 m; { %s } if (n == 16) return X2;'%LK]
for l in lpz:
 for a in als:
  for w in (0,1,2):
   hd=AL+(HAS2 if 'r = has' in l else HAS)+HAS.replace('has(','has2(').replace('return true','goto y').replace('return false; }','return false; y: return true; }')
   b=l+' '+a+' '+M+' return 0;'+(' err: return X;' if 'goto err' in l+a else '')
   if w==0: s='int f(Q* q, E* e) { %s }'%b
   elif w==1: s='static inline int g(Q* q, E* e) { %s }\nint f(Q* q, E* e) { return g(q, e); }'%b
   else: s='static inline int g(Q* q, E* e) { %s }\nint f(Q* q, E* e) { int r = g(q, e); if (r) return r; return 0; }'%b
   P.append(H0+(hd+s).replace('X2','(int)0x80410a0a').replace('X','0x80410a0a'))
C('00b76498','P1QP1E',*P)
if __name__=='__main__': main()

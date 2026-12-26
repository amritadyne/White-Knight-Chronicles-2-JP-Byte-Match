import warnings; warnings.simplefilter('ignore')
import nm5; from nm5 import *
o=body(F['00b76498'][2][1])
F.clear(); P=[]
SF=['do { v = __lwarx(p); n = CN; m = n < 16 ? 1 << (15 - n) : 0; w = (u16)(v | m); } while (!__stwcx(p, w));','do { v = __lwarx(p); n = CN; m = n < 16 ? 1 << (15 - n) : 0; h = v | m; } while (!__stwcx(p, h));','do { v = __lwarx(p); n = CN; m = n < 16 ? 1 << (15 - n) : 0; } while (!__stwcx(p, (v | m) & 0xffff));','do { v = __lwarx(p); n = CN; m = n < 16 ? 1 << (15 - n) : 0; h = v; h |= m; } while (!__stwcx(p, h));','do { v = __lwarx(p); n = CN; m = n < 16 ? 1 << (15 - n) : 0; v = (u16)(v | m); } while (!__stwcx(p, v));','do { h = __lwarx(p); n = CN2; m = n < 16 ? 1 << (15 - n) : 0; h |= m; } while (!__stwcx(p, h));']
for sf in SF:
 for cn in ('__cntlzw((u16)~%s) - 16','__cntlzw(~%s & 0xffff) - 16'):
  for ty in ('u32 n; u16 m;','int n; u16 m;','u32 n; u32 m;','int n; u32 m;','u32 n; int m;'):
   for l in lpz[:2]:
    b=l+' '+ty+' { volatile u32* p = &q->w2632; u32 v, w; u16 h; '+sf.replace('CN2',cn%'h').replace('CN',cn%'v')+' } if (n == 16) goto err; '+M+' return 0; err: return X;'
    P.append(H0+('int f(Q* q, E* e) { %s }'%b).replace('X','0x80410a0a'))
    b=l+' '+ty+' { volatile u32* p = &q->w2632; u32 v, w; u16 h; '+sf.replace('CN2',cn%'h').replace('CN',cn%'v')+' } if (n == 16) return X; '+M+' return 0;'
    P.append(H0+('static inline int g(Q* q, E* e) { %s }\nint f(Q* q, E* e) { return g(q, e); }'%b).replace('X','0x80410a0a'))
C('00b76498','P1QP1E',*P)
if __name__=='__main__': main()

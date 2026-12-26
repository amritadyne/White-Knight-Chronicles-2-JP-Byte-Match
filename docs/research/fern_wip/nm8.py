import nm7; from nm7 import *
F.clear(); P=[];Q=[]
CALL='fn_00b75f94((u32)q, (u32)q->w2688, (u32)q->tab[__cntlzw(t) - 16], (u32)(q->z + 384), a, b);'
for tk in TK.values():
 for ty in ('u16 a = 0, b = 0;','u16 b = 0, a = 0;'):
  for el in ('if (a | b)','if ((a | b) != 0)'):
   for t in ('u16 t = a | b; if (t) ','int t = a | b; if (t) ','u16 t = a | b; if (!t) return; '):
    for f1 in ('if (n + w.s.c < q->w2636) { %s { %s } } else { %s }','if (w.s.c + n < q->w2636) { %s { %s } } else { %s }'):
     for inv in (0,1):
      for em in ('m','u'):
       L='do { w.v = __ldarx(&q->st); %s } while (!__stdcx(&q->st, w.v));'
       L1=L%(f1%(el,X[0],tk)); L2=L%('if (e->h264 & w.s.b) { %s } else %s { %s }'%(tk,el,X[0]))
       if inv: L2=L%('if (!(e->h264 & w.s.b)) { %s { %s } } else { %s }'%(el,X[0],tk))
       b='%s if (!e) { W4 w; %s } else { W4 w; %s } %s%s'%(ty,L1,L2,t,CALL)
       if em=='m': P.append(H+'typedef E* PE __attribute__((mode(DI)));\nvoid f(Q* q, u32 n, PE e) { %s }'%b)
       else: Q.append(H+'void f(Q* q, u32 n, u64 e) { %s }'%b.replace('e->','((E*)e)->'))
C('00b7578c','P1QjP1E',*P);C('00b7578c','P1Qjy',*Q)
if __name__=='__main__': main()

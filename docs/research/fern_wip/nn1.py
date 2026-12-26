import nm9; from nm9 import *
z=body(F['00b7578c'][4][1]); print(z[z.index('void f('):])
F.clear(); P=[]
i=z.index('else { W4 w; ')+13; j=z.index('} while',i); j=z.index(';',j)+1
TKs=['b = w.s.a; w.s.b = 0; a = w.s.b0; w.s.a = 0; w.s.c = 0;']+list(TK.values())+['u16 m = w.s.b; b = w.s.a; w.s.b = 0; a = m; w.s.a = 0; w.s.c = 0;']
C1=['e->h264 & w.s.b','(e->h264 & w.s.b) != 0','w.s.b & e->h264','m0 & w.s.b']
EL=['if (a | b)','if (b | a)']
for tk in TKs[1:]:
 for c in C1:
  for el in EL:
   for x in X[:2]:
    q0='{ %s } else %s { %s }'%(tk,el,x)
    for w in ('do { w.v = __ldarx(&q->st); if (%s) %s } while (!__stdcx(&q->st, w.v));'%(c,q0),
      'for (;;) { w.v = __ldarx(&q->st); if (%s) %s if (__stdcx(&q->st, w.v)) break; }'%(c,q0),
      'while (1) { w.v = __ldarx(&q->st); if (%s) { %s if (__stdcx(&q->st, w.v)) break; } else { %s { %s } if (__stdcx(&q->st, w.v)) break; } }'%(c,tk,el,x),
      'l: w.v = __ldarx(&q->st); if (%s) %s if (!__stdcx(&q->st, w.v)) goto l;'%(c,q0),
      'do { w.v = __ldarx(&q->st); if (__builtin_expect(%s, 1)) %s } while (!__stdcx(&q->st, w.v));'%('('+c+') != 0',q0),
      'do { w.v = __ldarx(&q->st); if (!(%s)) { %s { %s } } else { %s } } while (!__stdcx(&q->st, w.v));'%(c,el,x,tk),
      'bool ok; do { w.v = __ldarx(&q->st); if (%s) %s ok = __stdcx(&q->st, w.v); } while (!ok);'%(c,q0),
      'do { w.v = __ldarx(&q->st); if (%s) %s } while (__builtin_expect(!__stdcx(&q->st, w.v), 0));'%(c,q0),
      'do { w.v = __ldarx(&q->st); if (%s) %s } while (__stdcx(&q->st, w.v) == 0);'%(c,q0)):
     if 'm0' in c: w='u32 m0 = e->h264; '+w
     P.append(z[:i]+w+z[j:])
C('00b7578c','P1QjP1E',*P)
if __name__=='__main__': main()

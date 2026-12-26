import nn1; from nn1 import *
F.clear(); P=[]
tk=TK['ab']
x='{ w.s.c += n; a = 0; b = 0; }'
for c in ('__builtin_expect(e->h264 & w.s.b, 1)','e->h264 & w.s.b','__builtin_expect((e->h264 & w.s.b) != 0, 1)','__builtin_expect(!!(e->h264 & w.s.b), 1)','__builtin_expect(e->h264 & w.s.b, 0)'):
 for c2 in ('b | a','__builtin_expect(b | a, 1)','__builtin_expect(b | a, 0)','__builtin_expect((b | a) != 0, 1)'):
  for lc in ('!__stdcx(&q->st, w.v)','__builtin_expect(!__stdcx(&q->st, w.v), 0)','__builtin_expect(__stdcx(&q->st, w.v) == 0, 1)','__builtin_expect(!__stdcx(&q->st, w.v), 1)','__builtin_expect(__stdcx(&q->st, w.v), 0) == 0'):
   for tk in TK.values():
    P.append(z[:i]+'do { w.v = __ldarx(&q->st); if (%s) { %s } else if (%s) %s } while (%s);'%(c,tk,c2,x,lc)+z[j:])
C('00b7578c','P1QjP1E',*P)
if __name__=='__main__': main()

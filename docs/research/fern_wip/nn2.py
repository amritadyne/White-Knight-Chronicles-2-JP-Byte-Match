import nn1; from nn1 import *
F.clear(); P=[]
R='%s { w.s.c += n; a = 0; b = 0; }'%EL[1]
for tk in list(TK.values()):
 for c,neg in (('e->h264 & w.s.b','!(e->h264 & w.s.b)'),('(u16)(e->h264 & w.s.b)','(u16)(e->h264 & w.s.b) == 0'),('m','!m')):
  pre='int m = e->h264 & w.s.b; ' if c=='m' else ''
  for w in ('for (;;) { LD if (C) { TK } else R if (SD) break; }',
   'for (;;) { LD if (C) { TK if (SD) goto out; continue; } R if (SD) goto out; }',
   'for (;;) { LD if (C) { TK } else { R } if (!SD) continue; break; }',
   'do { LD if (N) { if (!(b | a)) continue; w.s.c += n; a = 0; b = 0; } else { TK } } while (!SD);',
   'do { LD if (C) { TK goto s; } R s: ; } while (!SD);',
   'do { LD if (N) goto z; TK goto s; z: R s: ; } while (!SD);',
   'l: LD if (N) goto z; TK s: if (SD) goto out; goto l; z: R goto s;',
   'l: LD if (N) goto z; TK s: if (!SD) goto l; goto out; z: R goto s;',
   'l: LD if (C) { TK } else R if (SD) goto out; goto l;',
   'w.v = 0; while (1) { LD if (C) { TK } else R if (SD) goto out; }',
   'LD while (1) { if (C) { TK } else R if (SD) break; LD }',
   'bool ok = false; while (!ok) { LD if (C) { TK } else R ok = SD; }',
   'bool ok; do { LD if (C) { TK } else R ok = SD != 0; } while (!ok);'):
    w=w.replace('LD','w.v = __ldarx(&q->st); '+pre).replace('SD','__stdcx(&q->st, w.v)').replace('TK',tk).replace(' R',' '+R).replace('(C)','(%s)'%c).replace('(N)','(%s)'%neg)
    y=z[:i]+w+z[j:]
    y=y.replace('u16 t = ','out: u16 t = ') if 'goto out' in w else y
    y=y.replace('out: u16 t = b | a;','out: t = b | a;').replace('u16 a = 0, b = 0;','u16 a = 0, b = 0; u16 t;') if 'goto out' in w else y
    if pre: y=y.replace('W4 w; do','W4 w; do')
    P.append(y)
C('00b7578c','P1QjP1E',*P)
if __name__=='__main__': main()

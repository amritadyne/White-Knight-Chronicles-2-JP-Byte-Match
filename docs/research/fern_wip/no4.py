import no1; from no1 import *
z=open(os.environ['S']+'/keep/00b7578c_24.cpp').read()
i=z.index('else { W4 w; ')+5; j=z.index('} while',i); j=z.index('; }',j)+3
F.clear()
T='{ '+TKs+' }'; R='if (b | a) { w.s.c += n; a = 0; b = 0; }'
LD='w.v = __ldarx(&q->st);'; SD='__stdcx(&q->st, w.v)'
W=[]
for c in ('(e->h264 & w.s.b) > 0','(int)(e->h264 & w.s.b) > 0','(s64)(e->h264 & w.s.b) > 0','e->h264 & w.s.b','(e->h264 & w.s.b) >= 1'):
  W+=['do { %s if (%s) %s else %s } while (!%s);'%(LD,c,T,R,SD),
  'do { %s if (%s) %s else { %s goto s; } s: ; } while (!%s);'%(LD,c,T,R,SD),
  'do { %s if (!(%s)) { %s goto s; } %s s: ; } while (!%s);'%(LD,c,R,T,SD),
  'do { %s if (!(%s)) goto z; %s s: ; } while (!%s); goto out; z: %s goto s;'%(LD,c,T,SD,R),
  'for (;;) { %s if (%s) { %s if (!%s) continue; break; } %s if (%s) break; }'%(LD,c,T[1:-1],SD,R,SD),
  'for (;;) { %s if (%s) { %s if (%s) break; continue; } %s if (!%s) continue; break; }'%(LD,c,T[1:-1],SD,R,SD)]
OC=['if (__builtin_expect(!e, 1))']
for w in W:
  y=z[:i]+'{ W4 w; '+w+' }'+z[j:]
  if 'goto out' in w: y=y.replace('u16 t = b | a;','out: t = b | a;').replace('u16 a = 0, b = 0;','u16 a = 0, b = 0; u16 t;')
  C('00b7578c','P1QjP1E',y)
  k=y.index('if (__builtin_expect(!e, 1))'); k2=y.index('else { W4 w;'); 
  y2=y[:k]+'if (__builtin_expect(e != 0, 0)) '+y[k2+5:].split(' u16 t =')[0].split(' out: t =')[0]
  if 'goto out' not in w:
    rest=y[k2+5:]; m=rest.index(' u16 t ='); C('00b7578c','P1QjP1E',y2+' else '+y[k+28:k2]+rest[m:])
if __name__=='__main__': par('00b7578c',F['00b7578c'])

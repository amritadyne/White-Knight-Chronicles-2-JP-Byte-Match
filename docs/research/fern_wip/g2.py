import s9,itertools; from s9 import *
y=dict(F['00b15a14'])['a']; F.clear()
SETS='d.a = a; d.b = b; d.c = c; u32 z = t->f16; r->en();'
if y:
  assert SETS in y
  B=F.setdefault('00b15a14',[]); del B[:]
  st=['d.a = a;','d.b = b;','d.c = c;','u32 z = t->f16;']
  for i,p in enumerate(itertools.permutations(st)): B.append(('p%d'%i,y.replace(SETS,' '.join(p)+' r->en();')))
  for v in ('d.st(a, c, b);','d.s2(a, b, c);','d.s3(a, b, c);'):
    for w in (0,1):
      for f in ('u32 a, c, b;','u32 a, c; u32 b;','u32 a; u32 c; int b;'):
        t=y.replace(SETS,(v+' u32 z = t->f16;' if w else 'u32 z = t->f16; '+v)+' r->en();').replace('struct D {','struct D { void s2(u16 x, u16 y, u32 w) { a = x; b = y; c = w; } void s3(u32 x, u32 y, u32 w) { c = w; b = y; a = x; }').replace('u32 a, c, b;',f)
        B.append((v[2:4]+str(w)+f[-2:-1]+str(len(f)),t))

def main(): pass

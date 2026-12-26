import np8; from np8 import *
F.clear()
PRD='typedef R* PR __attribute__((mode(DI)));\ntypedef vector unsigned int* PV __attribute__((mode(DI)));\n'
SY3=SY2.replace('DECL','u32 mx, eq, cv; u8 port;').replace('ca.f = 0; ca.k = 0;','ca.k = 0; ca.f = 0;')
VV=['{ vector unsigned int z = {0, 0, 0, 0}; PV v = (PV)p; v[0] = z; v[1] = z; v[2] = z; v[3] = z; v[4] = z; v[5] = z; v[6] = z; v[7] = z; } ','{ vector unsigned int z = {0, 0, 0, 0}; PV v = (PV)p; for (int i = 0; i < 8; i++) v[i] = z; } ','{ vector unsigned int z = {0, 0, 0, 0}; vector unsigned int* v = (vector unsigned int*)t; v[0] = z; v[1] = z; v[2] = z; v[3] = z; v[4] = z; v[5] = z; v[6] = z; v[7] = z; } ','{ vector unsigned int z = {0, 0, 0, 0}; vector unsigned int* v = (vector unsigned int*)t; for (int i = 0; i < 8; i++) v[i] = z; } ']
LL=['for (IT i = 0; i < c; i++) { if (i + 1 == c) p->d[i] = LAST; else p->d[i] = 127; } ','for (IT i = 0; i < c; i++) { if (i == c - 1) p->d[i] = LAST; else p->d[i] = 127; } ','for (IT i = 0; i < c; i++) p->d[i] = i == c - 1 ? LAST : 127; ']
FN2=['t->mx = mx; t->s = s; t->cv = cv; t->st = 0; t->n = n; t->w72 = 0; t->eq = eq; t->w76 = 0; t->port = port; t->f0 = x0; t->f1 = x1; t->f2 = x2; t->w80 = 0; return 0;','t->mx = mx; t->cv = cv; t->s = s; t->eq = eq; t->port = port; t->f0 = x0; t->f1 = x1; t->f2 = x2; t->n = n; t->st = 0; t->w72 = 0; t->w76 = 0; t->w80 = 0; return 0;']
for v in VV:
 for nl in LL:
  for it,ct in (('int','int'),('u32','u32'),('int','u32')):
   for la in ('(u64)(((u32)t->d & ~7) | 3)','((u64)(u32)t->d & ~7ULL) | 3'):
     k=0 if v is VV[0] and nl is LL[0] else 1
     for f_ in FN2[:2-k]:
      l=nl.replace('IT',it).replace('LAST',la)
      pre=PRD+'static inline void li(R* t, PR p, %s c) { %s }\n'%(ct,l+v+'t->a = 0; t->b = 0; for (int i = 0; i < 31; i++) p->h[i] = -1; ')
      C('00b76218','P1RjP2Sp',H+pre+'int f(R* t, u32 n, Sp* s) { %s%s%s%s }'%(CK,SY3,'li(t, (PR)t, n + 1); ',f_))
if __name__=='__main__': par('00b76218',F['00b76218'],120)

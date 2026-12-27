from alt import *
exec(open(S+'/u2/yo3.py').read().split('import itertools')[1].split("A=[a")[0].replace('from alt import *',''))
V=[]
cp=['Sq y; y.op = 2; y.z = 0; y.c = k.c; y.d = k.d; y.a = k.a; y.b = k.b; *q = y;','q->op = 2; q->z = 0; q->c = k.c; q->d = k.d; q->a = k.a; q->b = k.b;','q->d = k.d; q->b = k.b; q->a = k.a; q->c = k.c; q->z = 0; q->op = 2;','q->b = k.b; q->a = k.a; q->d = k.d; q->c = k.c; q->z = 0; q->op = 2;','q->c = k.c; q->d = k.d; q->a = k.a; q->b = k.b; q->z = 0; q->op = 2;','Pk j = k; q->d = j.d; q->b = j.b; q->a = j.a; q->c = j.c; q->z = 0; q->op = 2;','Pk j = k; q->c = j.c; q->d = j.d; q->a = j.a; q->b = j.b; q->z = 0; q->op = 2;']
m1='Cm* m = t->m_0; m->m_12 = m->m_20 + 16; m->m_24 = 0;'
for x in cp:
 for ty in ('Cm* m = t->m_0; m->m_24 = 0; m->m_12 = m->m_20 + 16;','Cm* m = *(Cm* volatile*)&t->m_0; m->m_24 = 0; m->m_12 = m->m_20 + 16;','Cm* m = *(Cm* __attribute__((may_alias))*)&t->m_0; m->m_24 = 0; m->m_12 = m->m_20 + 16;'):
  for al in (0,1):
   z=s.replace(a,x).replace(m1,ty)
   if al: z=z.replace('struct Pk {','struct __attribute__((may_alias)) Pk {').replace('struct Sq {','struct __attribute__((may_alias)) Sq {')
   z=z.replace(b,'c->c = 0; c->b = 16; c->a = 16;')
   V.append(z)
import bat
r,D=bat.score('00b02e4c',V,fl=['-O2']); o=sorted(zip(r,range(len(r)))); print(o[:12]); bat.show('00b02e4c',D[o[0][1]],800)

from alt import *
import itertools,bat
exec(open(S+'/u2/yo3.py').read().split('import itertools')[1].split("A=[a")[0].replace('from alt import *',''))
V=[]
m1='Cm* m = t->m_0; m->m_12 = m->m_20 + 16; m->m_24 = 0;'
L='u16 kc = k.c, kd = k.d; u32 ka = k.a, kb = k.b; '
cp=[L+'q->d = kd; q->b = kb; q->a = ka; q->c = kc; q->z = 0; q->op = 2;', 'q->op = 2; q->z = 0; q->c = k.c; q->d = k.d; q->a = k.a; q->b = k.b;','q->d = k.d; q->b = k.b; q->a = k.a; q->c = k.c; q->z = 0; q->op = 2;']
for x in cp:
 for qv in ('volatile Sq*','Sq*'):
  for cv in ('volatile Cd*','Cd*'):
   for ma in (0,1):
    for mv in ('Cm* m = t->m_0; m->m_24 = 0; m->m_12 = m->m_20 + 16;','Cm* m = t->m_0; m->m_12 = m->m_20 + 16; m->m_24 = 0;'):
     z=s.replace(a,x).replace(m1,mv).replace('Sq* q = (Sq*)',qv+' q = ('+qv+')').replace('Cd* c = (Cd*)',cv+' c = ('+cv+')').replace('c = (Cd*)(','c = ('+cv+')(')
     if ma: z=z.replace('struct Sq {','struct __attribute__((may_alias)) Sq {').replace('struct Cd {','struct __attribute__((may_alias)) Cd {')
     V.append(z)
r,D=bat.score('00b02e4c',V,fl=['-O2']); o=sorted(zip(r,range(len(r)))); print(o[:12]); bat.show('00b02e4c',D[o[0][1]],800); open(S+'/keep/hz_00b02e4c.cpp','w').write(V[o[0][1]])

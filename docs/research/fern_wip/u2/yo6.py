from alt import *
exec(open(S+'/u2/yo3.py').read().split('import itertools')[1].split("A=[a")[0].replace('from alt import *',''))
V=[]
cp=['u16 kc = k.c, kd = k.d; u32 ka = k.a, kb = k.b; q->d = kd; q->b = kb; q->a = ka; q->c = kc; q->z = 0; q->op = 2;','Sq y; y.op = 2; y.z = 0; y.c = k.c; y.d = k.d; y.a = k.a; y.b = k.b; *q = y;','put(q, k.a, k.b, k.c, k.d);']
I2='static inline void put(Sq* q, u32 a, u32 b, u16 c, u16 d) { q->d = d; q->b = b; q->a = a; q->c = c; q->z = 0; q->op = 2; }'
m1='Cm* m = t->m_0; m->m_12 = m->m_20 + 16; m->m_24 = 0;'
for x in cp:
 for i2 in (0,1):
  for y in (b,'c->c = 0; c->b = 16; c->a = 16;','Cd w = { 16, 16, 0 }; *c = w;'):
   for cd in (0,1):
    z=s.replace(a,x).replace(m1,'Cm* m = t->m_0; m->m_24 = 0; m->m_12 = m->m_20 + 16;')
    z=z.replace('struct Sq {','struct __attribute__((may_alias)) Sq {')
    if cd: z=z.replace('struct Cd {','struct __attribute__((may_alias)) Cd {')
    if i2: z=re.sub(r'static inline void put.*',I2,z)
    V.append(z.replace(b,y))
import bat
r,D=bat.score('00b02e4c',V,fl=['-O2']); o=sorted(zip(r,range(len(r)))); print(o[:12]); bat.show('00b02e4c',D[o[0][1]],800); open(S+'/keep/hz_00b02e4c.cpp','w').write(V[o[0][1]])

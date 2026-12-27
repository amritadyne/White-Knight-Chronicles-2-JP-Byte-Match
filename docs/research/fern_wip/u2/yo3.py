from alt import *
import itertools
s=src('00b02e4c'); V=[]
a='q->z = 0; q->op = 2; q->c = k.c; q->d = k.d; q->a = k.a; q->b = k.b;'; assert a in s
b='c->b = 16; c->a = 16; c->c = 0;'
I='static inline void put(Sq* q, u32 a, u32 b, u16 c, u16 d) { q->op = 2; q->z = 0; q->c = c; q->d = d; q->a = a; q->b = b; }\nstatic inline void hd(Cd* c, int a, int b, int d) { c->a = a; c->b = b; c->c = d; }\n'
s=s.replace('\nvoid f(','\n'+I+'void f(')
A=[a,'Sq y = { 2, 0, k.c, k.d, k.a, k.b }; *q = y;','put(q, k.a, k.b, k.c, k.d);','u16 kc = k.c, kd = k.d; u32 ka = k.a, kb = k.b; q->op = 2; q->z = 0; q->c = kc; q->d = kd; q->a = ka; q->b = kb;','u16 kc = k.c, kd = k.d; u32 ka = k.a, kb = k.b; q->d = kd; q->b = kb; q->a = ka; q->c = kc; q->z = 0; q->op = 2;','q->z = 0; q->op = 2; *(Pq*)&q->c = *(Pq*)&k;']
Bb=[b,'c->c = 0; c->b = 16; c->a = 16;','c->a = 16; c->b = 16; c->c = 0;','hd(c, 16, 16, 0);','Cd w = { 16, 16, 0 }; *c = w;']
for x in A[:5]:
 for y in Bb: V.append(s.replace(a,x).replace(b,y))
run('00b02e4c',V,900)

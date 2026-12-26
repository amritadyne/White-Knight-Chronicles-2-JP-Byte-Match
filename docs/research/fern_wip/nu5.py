import nu4; from nu4 import *
F.clear()
wa=WAS[10]
P=orq(p4s[1:3][1])
EX=['(c->w28 << 8) | q','q | (c->w28 << 8)','q + (c->w28 << 8)','(u32)q | (c->w28 << 8)','(c->w28 << 8) + q','q ^ (c->w28 << 8)','(u32)(q | (int)(c->w28 << 8))','pk(c->w28, q)','pk2(q, c->w28)','pk3(c->w28, q)','(c->w28 * 256) | (u32)q','PRE']
TY=['int q','u32 q','s64 q','long q']
z+='''static inline u32 pk(u32 a, u32 b) { return (a << 8) | b; }
static inline u32 pk2(u32 b, u32 a) { return b | (a << 8); }
static inline u32 pk3(u32 a, u32 b) { u32 r = b; r |= a << 8; return r; }
'''
for e in EX:
 for t in TY:
  p4=P.replace('q | (c->w28 << 8)',e).replace('int q',t)
  if e=='PRE': p4=P.replace('fn_00bcdf70(gc, 65, q | (c->w28 << 8));','q |= c->w28 << 8; fn_00bcdf70(gc, 65, q);').replace('int q',t)
  if t!='int q': p4=p4.replace('(int)0x802100ff','(%s)(int)0x802100ff'%t.split()[0])
  C('00b7db6c','P1Cb',z+'void f(C* c, bool a) { fn_0105af08(c->m, 0); %sif (a) { %s%s%s%s%s} c->b53 = 0; fn_0105af28(c->m); }'%(AS,p1s[0],wa,P2,P3[0],p4))
if __name__=='__main__': r=par('00b7db6c',F['00b7db6c'],110); print([(x[0],x[2][-7:-4]) for x in r][:40])

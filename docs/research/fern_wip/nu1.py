import nt9; from nt9 import *
F.clear()
WR=['volatile u32* p = c->cur; p[0] = 0x41d6c; p[1] = i << 4; p[2] = 0x41d70; p[3] = %s; c->cur += 4; ','volatile u32* p = c->cur; p[0] = 0x41d6c; p[1] = i << 4; p += 2; p[0] = 0x41d70; p[1] = %s; p += 2; c->cur = (u32*)p; ','volatile u32* p = c->cur; p[0] = 0x41d6c; p[1] = i << 4; volatile u32* q = p + 2; q[0] = 0x41d70; q[1] = %s; c->cur = (u32*)q + 2; ','volatile u32* p = c->cur; *p++ = 0x41d6c; *p++ = i << 4; *p++ = 0x41d70; *p++ = %s; c->cur = (u32*)p; ','m1(c, 0x41d6c, i << 4); m1(c, 0x41d70, %s); ','m4(c, 0x41d6c, i << 4); m4(c, 0x41d70, %s); ','c->cur[0] = 0x41d6c; c->cur[1] = i << 4; c->cur += 2; c->cur[0] = 0x41d70; c->cur[1] = %s; c->cur += 2; ','volatile u32* p = c->cur; p[0] = 0x41d6c; p[1] = i << 4; p[2] = 0x41d70; p[3] = %s; c->cur = (u32*)&p[2] + 2; ']
for wr in WR:
 for sw in SW[:1]:
  for a,b in CL:
   for va in (0,1):
    for ip in ('u32 i','u32 i, u32 v0'):
     zz=z if not va else z.replace('u32* cur;','volatile u32* cur;')
     w=wr if not va else wr.replace('(u32*)','(volatile u32*)').replace('u32* p = c->cur','u32* p = c->cur')
     if ip!='u32 i': continue
     C('00b7f15c','P1C',zz+'static inline void m1(Ct* c, u32 a, u32 b) { volatile u32* p = c->cur; p[0] = a; p[1] = b; c->cur = (u32*)p + 2; }\nstatic inline void m4(Ct* c, u32 a, u32 b) { c->cur[0] = a; c->cur[1] = b; c->cur += 2; }\nstatic inline void be(Ct** cc, u32 i, u32 v) { Ct* c = *cc; %s%s}\nvoid f(C* c) { for (;;) { u32* r = fn_0105ad88(71); if (!(c->w44 > *r)) break; g.w664 = fn_01058d68(); sc1(30, 141); } %s%sfn_00bce260(gc, c->w28); %s fn_00ae33f8(gc); if (!c->b52) { %s fn_00ae33f8(gc); c->b52 = 1; } c->w28 = (c->w28 + 1) & 1; }'%(RV[0].replace('(u32*)',''),w%sw,LP[0],IF[1],a.replace('be(gc','be(&gc'),b.replace('be(gc','be(&gc')))
if __name__=='__main__': r=par('00b7f15c',F['00b7f15c'],90); print([(x[0],x[2][-7:-4]) for x in r][:40])

import nt8; from nt8 import *
F.clear()
WR=['u32* p = c->cur; p[0] = 0x41d6c; p[1] = i << 4; p += 2; p[0] = 0x41d70; p[1] = %s; c->cur = p + 2; ','u32* p = c->cur; *p++ = 0x41d6c; *p++ = i << 4; *p++ = 0x41d70; *p++ = %s; c->cur = p; ','u32* p = c->cur; p[0] = 0x41d6c; p[1] = i << 4; p[2] = 0x41d70; p[3] = %s; c->cur = &p[4]; ','m1(c, 0x41d6c, i << 4); m1(c, 0x41d70, %s); ','volatile u32* p = c->cur; p[0] = 0x41d6c; p[1] = i << 4; p[2] = 0x41d70; p[3] = %s; c->cur = (u32*)p + 4; ','volatile u32* p = c->cur; p[0] = 0x41d6c; p[1] = i << 4; p += 2; p[0] = 0x41d70; p[1] = %s; c->cur = (u32*)p + 2; ','u32* p = c->cur; m2(p, 0x41d6c, i << 4); p = m3(p); m2(p, 0x41d70, %s); c->cur = m3(p); ']
CL=[('be(gc, 71, ++c->w44);','be(gc, 72, ++c->w48);'),('c->w44++; be(gc, 71, c->w44);','c->w48++; be(gc, 72, c->w48);')]
WL=['while (c->w44 > rd(71))','for (;;) { u32* r = fn_0105ad88(71); if (!(c->w44 > *r)) break;']
for wr in WR:
 for sw in SW[:2]:
  for a,b in CL:
   for pre in ('','Ct* c = *cc; '):
    pt='Ct** cc' if pre else 'Ct* c'; g_=lambda s:s.replace('be(gc','be(&gc') if pre else s
    C('00b7f15c','P1C',z+'static inline u32 rd(u32 i) { return *fn_0105ad88(i); }\nstatic inline void m1(Ct* c, u32 a, u32 b) { u32* p = c->cur; p[0] = a; p[1] = b; c->cur = p + 2; }\nstatic inline void m2(u32* p, u32 a, u32 b) { p[0] = a; p[1] = b; }\nstatic inline u32* m3(u32* p) { return p + 2; }\nstatic inline void be(%s, u32 i, u32 v) { %s%s%s}\nvoid f(C* c) { for (;;) { u32* r = fn_0105ad88(71); if (!(c->w44 > *r)) break; g.w664 = fn_01058d68(); sc1(30, 141); } %s%sfn_00bce260(gc, c->w28); %s fn_00ae33f8(gc); if (!c->b52) { %s fn_00ae33f8(gc); c->b52 = 1; } c->w28 = (c->w28 + 1) & 1; }'%(pt,pre,RV[0],wr%sw,LP[0],IF[0],g_(a),g_(b)))
if __name__=='__main__': r=par('00b7f15c',F['00b7f15c'],90); print([(x[0],x[2][-7:-4]) for x in r][:20])

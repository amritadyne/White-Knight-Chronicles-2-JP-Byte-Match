import nu2; from nu2 import *
F.clear()
p1s=[P1.replace('(c->w40 & 1) ? 3 : 1','(c->w40 & 1) == 0 ? 1 : 3'),P1.replace('(c->w40 & 1) ? 3 : 1','!(c->w40 & 1) ? 1 : 3')]
p4s=[P4,P4b,P4b.replace('int q; while ((q = fn_0105ab48(gc, c->w28)) == (int)0x802100ff) sc1(30, 141);','int q = fn_0105ab48(gc, c->w28); while (q == (int)0x802100ff) { sc1(30, 141); q = fn_0105ab48(gc, c->w28); }'),P4b.replace('int q; while ((q = fn_0105ab48(gc, c->w28)) == (int)0x802100ff) sc1(30, 141);','int q; for (;;) { q = fn_0105ab48(gc, c->w28); if (q != (int)0x802100ff) break; sc1(30, 141); }')]
p2s=[P2,P2.replace('c->w40++; c->b54 = 1;','c->b54 = 1; c->w40++;')]
for p1 in p1s[:1]:
 for p4 in p4s:
  for p2 in p2s:
   for fp in ('u8','u32'):
    for p3 in P3:
     zz=z.replace('fn_00bce100(Ct*, u8)','fn_00bce100(Ct*, %s)'%fp)
     C('00b7db6c','P1Cb',zz+'void f(C* c, bool a) { fn_0105af08(c->m, 0); %sif (a) { %s%s%s%s%s} c->b53 = 0; fn_0105af28(c->m); }'%(AS,p1,WA,p2,p3,p4))
if __name__=='__main__': r=par('00b7db6c',F['00b7db6c'],110); print([(x[0],x[2][-7:-4]) for x in r][:40])

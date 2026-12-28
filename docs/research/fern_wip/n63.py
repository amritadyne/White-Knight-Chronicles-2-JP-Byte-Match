from n60 import *
B=[(x,n) for x,n in J if n[3]=='long' and n[4]==0 and n[1]<3]
J=[]
CR=[('static Ob* mk(Cf z, void* w) { return new (10) Ob(z, w); }','Ob::mk(Cf(), c->w)'),
('static Ob* mk(const Cf& y, void* w) { Cf z(y); return new (10) Ob(z, w); }','Ob::mk(Cf(), c->w)'),
('static Ob* mk(void* w, Cf z = Cf()) { return new (10) Ob(z, w); }','Ob::mk(c->w)'),
('static Ob* mk(void* w) { Cf y; Cf z = y; return new (10) Ob(z, w); }','Ob::mk(c->w)'),
('static Ob* mk(void* w) { Cf z = zr(); return new (10) Ob(z, w); }','Ob::mk(c->w)'),
('static Ob* mk(u32 w, Cf z) { return new (10) Ob(z, (void*)w); }','Ob::mk((u32)c->w, Cf())'),
('static Ob* mk(Cf z, void* w) { void* m = fn_0002baf8(208, K(10)); if (m) ct(m, &z, w); return (Ob*)m; }','Ob::mk(Cf(), c->w)'),
('static void mk(Ob*& o, Cf z, void* w) { o = new (10) Ob(z, w); }','ASSIGN')]
for x,n in B:
  for ci,(d,e) in enumerate(CR):
    for rf in ('const Cf&','Cf'):
      for q in (0,1):
        y=x.replace('Ob(Cf, void*)','Ob(%s, void*)'%rf).replace('struct Ob {','static inline Cf zr() { Cf t; return t; }\nextern "C" void ct(void*, Cf*, void*) __asm__("fn_00bc4260");\nstruct Ob {').replace('static void* operator new(',d+' static void* operator new(')
        y=y.replace('p->a_ = new (10) Ob(Cf(), c->w);','p->a_ = %s;'%e if e!='ASSIGN' else 'Ob::mk(p->a_, Cf(), c->w);')
        if q: y=y.replace('p->he()','q->he()').replace('p->a_','q->a_').replace('p->b_','q->b_').replace('p->c_','q->c_')
        J.append((y,n[:3]+(ci,rf,q)))
R=sorted(ThreadPool(3).map(g,list(enumerate(J)))); print(len(J),*R[:6],sep='\n')
for z in range(8): print(z,[r for r in R if r[1][3]==z][:1])
open(S+'/bdi.cpp','w').write(J[R[0][2]][0]); print(swd.ERR[:1])
def nn(I):
    return [y for y in I]
def st(I):
    # slot-insensitive tail window
    i=[k for k,y in enumerate(I) if 'li r4,10' in y][0]; return I[i-22:i+18]
for k in ('v','vv','un'):
  for ci in range(6):
    r=[r for r in R if r[1][0]==k and r[1][1]==1 and r[1][3]==ci][0]
    I=swd.compf('fn_00bde764',1,J[r[2]][0],['-O2','-fno-exceptions'])[1]; W=st(I)
    print(k,ci,r[:2],[y for y in W if y.startswith(('lvx','stvx','li r0,0')) or ',8(r30)' in y or 'addi r3' in y or y.startswith('stw r')])
print([y for y in st(T)])

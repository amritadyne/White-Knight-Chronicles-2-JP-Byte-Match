import r2; from r2 import *
F.clear()
# 00b149d8: read four values, push {a, c, d}
R16=RD.replace('virtual int v16();','virtual void v16(void*, int);')
P5=P4.replace('T& operator[](int i) { return d[i]; } };',AVG+AVP+'T& operator[](int i) { return d[i]; } };',1)
P5=PLN+P5
H='struct E3 { u32 a, b, c; E3(u32 x, u32 y, u32 z) : a(x), b(y), c(z) {} };\nstruct T { char x[52]; Ar<E3> a; };\n'
V={'0':'u16 a, b; u32 c, d; r->v16(&a, 2); r->v16(&b, 2); r->v16(&c, 4); r->v16(&d, 4); if (d) o->a.push(E3(a, c, d));',
'1':'u16 a, b; u32 c, d; r->v16(&a, 2); r->v16(&b, 2); r->v16(&c, 4); r->v16(&d, 4); if (d == 0) return; E3 e(a, c, d); o->a.push(e);'}
CT={'0':'','1':'struct E3 { u32 a, b, c; E3(u32 x, u32 y, u32 z) : a(x), b(y), c(z) {} E3(const E3& o) { a = o.a; c = o.c; b = o.b; } };','2':'struct E3 { u32 a, b, c; E3() {} };'}
for k,v in V.items():
  for c,x in CT.items():
    h=H if not x else H.replace(H[:H.index('\n')],x)
    if c=='2': v2=v.replace('o->a.push(E3(a, c, d));','{ E3 e; e.a = a; e.b = c; e.c = d; o->a.push(e); }').replace('E3 e(a, c, d);','E3 e; e.a = a; e.b = c; e.c = d;')
    else: v2=v
    for sg in (0,1):
      F.setdefault('00b149d8',[]).append((k+c+str(sg),W+P5+R16+h+('void f(void*, Rd* r, T* o) { %s }\n// as ._Z1fPvP2RdP1T 00b149d8\n' if not sg else 'void f(void*, Rd& r_, T* o) { Rd* r = &r_; %s }\n// as ._Z1fPvR2RdP1T 00b149d8\n')%v2))
if __name__=='__main__': main()

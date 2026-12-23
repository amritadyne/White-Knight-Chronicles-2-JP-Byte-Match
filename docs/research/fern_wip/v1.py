import t8; from t8 import *
F.clear()
def A_(a,k,t): F.setdefault(a,[]).append((k,t))
RR=RD.replace('virtual int v16();','virtual int v16(void*, int);')
assert RR!=RD
# readers of n values
for a,kd,ty in (('00ae4ec4',3,'int'),('00ae5020',4,'float')):
  i=RR.index('struct Rd {'); 
  R2=RR.replace('virtual int v17(); };','virtual int v17(); bool rI(%s*, u32, u16, u16); };'%ty)
  h='struct stub_N;\n'+nt('void','fn_00ae4e2c','void*, u16')
  L1=['for (u32 i = 0; i < n; i++) { v16(d, 4); d++; }','for (u32 i = 0; i < n; i++) v16(d++, 4);','for (u32 i = 0; i < n; i++) v16(&d[i], 4);','for (u32 i = 0; i != n; i++) v16(d++, 4);']
  L2=['for (u32 i = 0; i < c - n; i++) { %s x; v16(&x, 4); }'%ty,'u32 m = c - n; for (u32 i = 0; i < m; i++) { %s x; v16(&x, 4); }'%ty,'%s x; for (u32 i = 0; i < c - n; i++) v16(&x, 4);'%ty]
  for p,x in enumerate(L1):
   for q,y in enumerate(L2):
    for z,cd in enumerate(('if (c < n || k != %d) { fn_00ae4e2c(this, c); return false; }'%kd,'if (c >= n && k == %d) { BODY return true; } fn_00ae4e2c(this, c); return false;'%kd)):
     b=x+' '+y; bd=cd.replace('BODY',b) if z else cd+' '+b+' return true;'
     A_(a,'%d%d%d'%(p,q,z),W+PF.split('struct stub_C')[0]*0+R2+h+'bool Rd::rI(%s* d, u32 n, u16 k, u16 c) { %s }\n// as ._ZN2Rd2rIEP%sjtt %s\n'%(ty,bd,ty[0],a))
EX='extern "C" { bool fn_00ae4d4c(Rd*, u16*, u16*, u16*); void fn_00ae4e2c(Rd*, u32); bool fn_00ae4ec4(Rd*, int*, u32, u16, u16); bool fn_00ae5020(Rd*, float*, u32, u16, u16); bool fn_00ae3b08(Rd*, int*, u16, u16); }\n'
NX='fn_00ae4d4c(r, &k, &x, &b)'
LF={'w':'while (%s) { %%s }'%NX,'f':'for (bool m = %s; m; m = %s) { %%s }'%(NX,NX)}
for l,lf in LF.items():
  for i,dc in enumerate(('u16 k, x, b;','u16 k, b, x;')):
   for j,dv in enumerate(('int v;','{')):
    s='switch (k) { case 4: case 7: case 8: case 9: case 11: %sif (fn_00ae4ec4(r, &v, 1, x, b)) fn_00b20fdc(h->o, h->a, h->b, k, v);%s break; case 5: case 6: case 10: case 12: %sif (fn_00ae3b08(r, &v, x, b)) fn_00b20fdc(h->o, h->a, h->b, k, v);%s break; default: fn_00ae4e2c(r, b); break; }'%(('','','','') if j==0 else ('{ int v; ','}','{ int v; ','}'))
    A_('00b13c18',l+str(i)+str(j),W+RR+EX+'extern "C" void fn_00b20fdc(void*, int, int, int, int);\nstruct H { void* o; int a, b; };\nvoid f(void*, Rd* r, H* h) { %s %s %s }\n// as ._Z1fPvP2RdP1H 00b13c18\n'%(dc,'int v;' if j==0 else '',lf%s))
P5=P4.replace('T& operator[](int i) { return d[i]; } };',AVG+AVP+'T& operator[](int i) { return d[i]; } };',1); P5=PLN+P5
E1='struct Ki { int k, v; Ki(int a, int b) : k(a), v(b) {} };\nstruct Kf { int k; float v; Kf(int a, float b) : k(a), v(b) {} };\nstruct O { char x[8]; Ar<Ki> a; Ar<Kf> f; };\n'
for l,lf in LF.items():
  for i,dc in enumerate(('u16 k, b, x;',)):
   for j,vb in enumerate(('x == 1','x == 1 ? 1 : 0','(u32)x == 1')):
    for q,rf in enumerate(('','Ar<Ki>& A = o->a; Ar<Kf>& B = o->f;')):
     a_,f_=('A','B') if q else ('o->a','o->f')
     s='switch (k) { case 6: case 7: case 9: %s.push(Ki(k, %s)); break; case 16: case 24: { float v; if (fn_00ae5020(r, &v, 1, x, b)) %s.push(Kf(k, v)); break; } case 14: case 15: { int v; if (fn_00ae4ec4(r, &v, 1, x, b)) %s.push(Ki(k, v)); break; } default: fn_00ae4e2c(r, b); break; }'%(a_,vb,f_,a_)
     A_('00b15308',l+str(i)+str(j)+str(q),W+P5+RR+EX+E1+'void f(void*, Rd* r, O* o) { %s %s %s }\n// as ._Z1fPvP2RdP1O 00b15308\n'%(dc,rf,lf%s))
if __name__=='__main__': main()

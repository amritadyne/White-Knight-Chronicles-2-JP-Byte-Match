import v3; from v3 import *
b13=dict(F['00b13c18'])['c']; b15=dict(F['00b15308']); F.clear()
I='void f(void*,'
C1='fn_00ae4ec4(r, &v, 1, x, b)'; C2='fn_00ae3b08(r, &v, x, b)'
assert C1 in b13 and C2 in b13
W1={'a':('','%s','%s'),
'b':('static inline bool r1(Rd* r, int& v, u16 x, u16 b) { return fn_00ae4ec4(r, &v, 1, x, b); }\nstatic inline bool r2(Rd* r, int& v, u16 x, u16 b) { return fn_00ae3b08(r, &v, x, b); }\n','r1(r, v, x, b)','r2(r, v, x, b)'),
'c':('static inline bool r1(Rd* r, int* v, u32 x, u32 b) { return fn_00ae4ec4(r, v, 1, x, b); }\n','r1(r, &v, x, b)',C2)}
for k,(h,x1,x2) in W1.items():
  t=b13 if k=='a' else b13.replace(C1,x1).replace(C2,x2).replace(I,h+I)
  A_('00b13c18',k,t)
  A_('00b13c18',k+'r',t.replace('bool fn_00ae4ec4(Rd*, int*, u32,','bool fn_00ae4ec4(Rd*, int*, int,'))
  A_('00b13c18',k+'i',t.replace('bool fn_00ae4ec4','int fn_00ae4ec4').replace('bool fn_00ae3b08','int fn_00ae3b08'))
  A_('00b13c18',k+'v',t.replace('Rd*, int*, u32,','void*, void*, u32,').replace('Rd*, int*, u16, u16','void*, void*, u16, u16'))
  A_('00b13c18',k+'m',t.replace('bool fn_00ae4d4c(Rd*,','bool fn_00ae4d4c(void*,').replace('void fn_00ae4e2c(Rd*,','int fn_00ae4e2c(void*,'))
  A_('00b13c18',k+'s',t.replace('case 4: case 7: case 8: case 9: case 11: if','case 4: case 7: case 8: case 9: case 11: { int v; if').replace('k, v); break; case 5','k, v); break; } case 5').replace('case 12: if','case 12: { int v; if').replace('k, v); break; default','k, v); break; } default').replace('int v; switch','switch'))
  A_('00b13c18',k+'o',t.replace('fn_00b20fdc(o, a, bb, k, v)','{ int q = v; fn_00b20fdc(o, a, bb, k, q); }'))
  A_('00b13c18',k+'t',t.replace('u16 k, x, b;','struct { u16 k, x, b; } z;').replace('&k, &x, &b','&z.k, &z.x, &z.b').replace('switch (k)','switch (z.k)').replace('x, b)','z.x, z.b)').replace('bb, k, v','bb, z.k, v').replace('(r, b)','(r, z.b)').replace('u16 z.x','u16 x'))
if __name__=='__main__': main()

import v4; from v4 import *
b=dict(F['00b13c18'])['a']; F.clear()
f0=b
A_('00b13c18','ref',b.replace('Rd*, int*,','Rd*, int&,').replace('r, &v,','r, v,'))
A_('00b13c18','un',b.replace('int v;','union { int i; float f; } v;').replace('&v','&v.i').replace('k, v)','k, v.i)'))
A_('00b13c18','st',b.replace('int v;','struct { int i; } v;').replace('&v','&v.i').replace('k, v)','k, v.i)'))
A_('00b13c18','st2',b.replace('int v;','struct { int i; } v;').replace('&v','(int*)&v').replace('k, v)','k, v.i)'))
A_('00b13c18','ch',b.replace('int v;','char v[4];').replace('&v','(int*)v').replace('k, v)','k, *(int*)v)'))
A_('00b13c18','p',b.replace('int v;','int v; int* p = &v;').replace('r, &v','r, p'))
A_('00b13c18','p2',b.replace('int v;','int v; int* p = &v;').replace('r, &v','r, p').replace('k, v)','k, *p)'))
A_('00b13c18','ob',b.replace('int v;','Vv v;').replace('&v','v.p()').replace('k, v)','k, v.i)').replace('void f(void*,','struct Vv { int i; int* p() { return &i; } };\nvoid f(void*,'))
A_('00b13c18','ob2',b.replace('int v;','Vv v;').replace('&v','v').replace('k, v)','k, v)').replace('void f(void*,','struct Vv { int i; operator int*() { return &i; } operator u32() { return i; } };\nvoid f(void*,'))
A_('00b13c18','fl',b.replace('int v;','float v;').replace('&v','(int*)&v').replace('k, v)','k, *(int*)&v)'))
A_('00b13c18','lp',b.replace('u16 k, x, b;','').replace('while (fn_00ae4d4c(r, &k, &x, &b)) {','for (;;) { u16 k, x, b; if (!fn_00ae4d4c(r, &k, &x, &b)) break;'))
A_('00b13c18','go',b.replace('while (fn_00ae4d4c(r, &k, &x, &b)) {','ag: if (fn_00ae4d4c(r, &k, &x, &b)) {').replace('break; } }','break; } goto ag; }'))
A_('00b13c18','go2',b.replace('default: fn_00ae4e2c(r, b); break; }','default: fn_00ae4e2c(r, b); continue; }'))
s=b[b.index('switch (k)'):b.index(' }\n// as')]
A_('00b13c18','if',b.replace(s,'u32 z = 1ull << k; ' +s) if 0 else b.replace('int v; ',''). replace('u16 k, x, b;','u16 k, x, b; int v;') )
A_('00b13c18','vo',b.replace('int v;','volatile int v;').replace('&v','(int*)&v'))
for fl in ('w','f'):
  t=b if fl=='w' else b.replace('while (fn_00ae4d4c(r, &k, &x, &b))','for (bool m = fn_00ae4d4c(r, &k, &x, &b); m; m = fn_00ae4d4c(r, &k, &x, &b))')
  A_('00b13c18',fl+'P',t.replace('bool fn_00ae4ec4(Rd*, int*, u32, u16, u16)','bool fn_00ae4ec4(Rd*, u32*, u32, u16, u16)').replace('bool fn_00ae3b08(Rd*, int*,','bool fn_00ae3b08(Rd*, u32*,').replace('int v;','u32 v;'))
  A_('00b13c18',fl+'Q',t.replace('bool fn_00ae3b08(Rd*, int*,','bool fn_00ae3b08(Rd*, u32*,').replace('fn_00ae3b08(r, &v','fn_00ae3b08(r, (u32*)&v'))
if __name__=='__main__': main()

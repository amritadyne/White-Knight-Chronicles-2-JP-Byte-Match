import os,re
src=open(os.environ['S']+'/u2/qz3.py').read(); exec(src[:src.index("s=open(S+'/best/00b5c894")])
s=open(S+'/keep/qz_00b07e74.cpp').read(); V=[]
E='extern char lbl_01550424[];'; C='fn_0105ab88(lbl_01550424 + 16)'; assert E in s and C in s
for d,c in (('struct Mt { int x[2]; }; struct Gg { char z[16]; Mt m; }; extern Gg lbl_01550424;','fn_0105ab88(&lbl_01550424.m)'),
 ('struct Mt { int x[2]; void s() { fn_0105ab88(this); } }; struct Gg { char z[16]; Mt m; }; extern Gg lbl_01550424;','lbl_01550424.m.s()'),
 ('struct Mt { int x[2]; void s() { fn_0105ab88(x); } }; struct Gg { char z[16]; Mt m; void w() { m.s(); } }; extern Gg lbl_01550424;','lbl_01550424.w()'),
 ('struct Gg { int z[4]; int m[2]; }; extern Gg lbl_01550424;','fn_0105ab88(lbl_01550424.m)'),
 ('struct Gg { int z[4]; int m[2]; }; extern Gg lbl_01550424;','fn_0105ab88((void*)((char*)&lbl_01550424 + 16))'),
 ('extern int lbl_01550424[];','fn_0105ab88(&lbl_01550424[4])')):
 for p in ('void*','int*','u32','const void*'):
  y=s.replace(E,'').replace('void fn_0105ab88(char*);','void fn_0105ab88(%s);'%p); y=y.replace('static inline Hd* at(',d+'\nstatic inline Hd* at(',1)
  cc=c
  if p=='u32': cc=re.sub(r'fn_0105ab88\((.*)\)$',r'fn_0105ab88((u32)\1)',c); y=y.replace('fn_0105ab88(this)','fn_0105ab88((u32)this)').replace('fn_0105ab88(x)','fn_0105ab88((u32)x)')
  if p=='int*': cc=re.sub(r'fn_0105ab88\((.*)\)$',r'fn_0105ab88((int*)\1)',c); y=y.replace('fn_0105ab88(this)','fn_0105ab88((int*)this)')
  V.append(y.replace(C,cc))
r,D=bat.score('00b07e74',V,fl=['-O2']);print(r); go('00b07e74',V)

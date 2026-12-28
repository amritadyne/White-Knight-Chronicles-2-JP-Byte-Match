from n80 import *
J=[]
U='unsigned long long'
DT={
'a':'~V() { %(c)s U h = (u32)this; V* v = (V*)(u32)h; %(rv)s }',
'b':'static void fr(U h) { V* v = (V*)(u32)h; %(rv)s } ~V() { %(c)s fr((u32)this); }',
'c':'static void fr(U h) { V* v = (V*)(u32)h; %(rv)s } ~V() { U h = (u32)this; %(c)s fr(h); }',
'd':'static void fr(U h) { ((V*)(u32)h)->rst(); } ~V() { U h = (u32)this; ((V*)this)->clr(); fr(h); }',
'e':'static void fr(U h) { V* v = (V*)(u32)h; %(rv)s } ~V() { %(c)s fr((U)this); }',
'f':'~V() { U h = (U)this; %(c)s V* v = (V*)(u32)h; %(rv)s }',
'g':'static void fr(long long h) { V* v = (V*)(int)h; %(rv)s } ~V() { %(c)s fr((u32)this); }',
'h':'~V() { %(c)s __extension__ union { U h; } u; u.h = (u32)this; V* v = (V*)(u32)u.h; %(rv)s }',
}
for dn,d in DT.items():
  for o1 in ((1,2,3,0),(1,0,2,3),(0,1,2,3)):
    for o2 in ((1,2,3,0),(1,0,2,3),(0,1,2,3)):
      for ty in ('int x, y, z, w;','int* x; int y, z, w;','int x; char *y, *z, *w;','void* x; int* y; int* z; int* w;','u32 x; int y; char* z; char* w;'):
        for ord_ in (0,1):
          Vd='struct V { %s void rst() { %s } void clr() { %s } %s };'%(ty,st(o2),st(o1),(d%{'c':st(o1),'rv':st(o2,'v->')}).replace('U ',U+' ').replace('(U)','(%s)(u32)'%U))
          B='struct Bs { virtual ~Bs() { fn_00085244(this); } static void operator delete(void* p) { fn_00085244(p); } };\n'
          if ord_: x=W+Vd+'\n'+B+'struct Cl : Bs { u32 q[9]; V a, b, c, d, e, f; virtual ~Cl(); };\nCl::~Cl() { }\n'
          else: x=W+Vd+'\n'+B+'struct Md { V a, b, c, d, e, f; }; struct Cl : Bs { u32 q[9]; Md m; virtual ~Cl(); };\nCl::~Cl() { }\n'
          J.append((x,(dn,o1,o2,ty,ord_,'-fno-exceptions')))
R=sorted(ThreadPool(3).map(g,list(enumerate(J)))); print(len(J),*R[:8],sep='\n'); print(sum(r[0]==9999 for r in R),swd.ERR[:1])
for d in DT: print(d,[r[:2] for r in R if r[1][0]==d][:1])
open(S+'/bea.cpp','w').write(J[R[0][2]][0])

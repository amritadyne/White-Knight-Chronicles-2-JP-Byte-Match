from rf1 import *
import re
A='00b31afc'; v0=open(S+'/keep/qz_00b31afc.cpp').read(); W=[v0]
for th in (0,1):
 v=v0 if not th else v0.replace(' throw()','')
 for sub in ('struct A2 { Pn<Q8> v[2]; Pn<Q8>& operator[](int i) { return v[i]; } A2() {} };','struct A2 { Pn<Q8> v[2]; Pn<Q8>& operator[](int i) { return v[i]; } };','struct A2 { Pn<Q8> v[2]; Pn<Q8>& operator[](int i) { return v[i]; } A2() {} ~A2() {} };','struct A2 { Pn<Q8> v[2]; Pn<Q8>& operator[](int i) { return v[i]; } A2() : v() {} };'):
  W.append(v.replace('struct T {',sub+'\nstruct T {',1).replace('Pn<Q8> a[2];','A2 a;'))
 W.append(v.replace('struct T {','struct Bz { u32 h; Bz() {} ~Bz() {} };\nstruct T {',1))
 W.append(v.replace('b20 = false; b21 = false;','').replace('T::T() {','T::T() : b20(false), b21(false) {'))
 for t2 in ('Pn() { clr0(); } void clr0() { p = 0; n = 0; }','Pn() { n = 0; p = 0; }','Pn() : p(), n() {}'):
  W.append(re.sub(r'Pn\(\) [^}]*\}',t2,v,1))
 W.append(v.replace('T();','T(); ~T(); ').replace('T::T()','T::~T() { }\nT::T()'))
r,D=bat.score(A,W,fl=['-O3']); print(r); i=r.index(min(r)); bat.show(A,D[i],900)
b=[w for w,x in zip(W,r) if x==4]; X=[]
for w in b:
  X.append(w); X.append(w.replace('u32 fn_00bcdf30','void* fn_00bcdf30').replace('fn_01059208(void*, u32,','fn_01059208(void*, void*,').replace('{ u32 h; Pn','{ void* h; Pn').replace('struct Bz { u32 h;','struct Bz { void* h;'))
g3(A,X)

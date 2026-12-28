import re,os
S=os.environ['S']
from k3 import *
exec(open(S+'/m25.py').read().split("CP=[")[0].split("print('-----')")[1])
print('-----')
a='00c36200'
E='struct E { u32 a, b, c; struct Sub { char c[16]; ~Sub() __asm__("fn_00c2f8d8"); } s; E(const E& o) __asm__("fn_00c2ee04"); %s };\n'
CP=['l = ucopy(r.f, r.l, f);','l = uc3(It(r.f), It(r.l), f);','l = zz(It(r.f), It(r.l), f);','l = zy(It(r.f), It(r.l), f);','l = zx(It(r.f), It(r.l), f);']
Z='''    GV_AI static T* zz(It a, It b, T* d) { T* nx = d; try { for (; a.p != b.p; ++a.p, ++d) construct(d, *a.p); } catch (...) { for (; nx != d; ++nx) destroy1(nx); throw; } return d; }
    GV_AI static T* zy(It a, const It& b, T* d) { T* nx = d; try { for (; a.p != b.p; ++a.p, ++d) construct(d, *a.p); } catch (...) { for (; nx != d; ++nx) destroy1(nx); throw; } return d; }
    GV_AI static T* zx(It a, It b, T* d) { T* nx = d; try { for (; a.p != b.p; ++a.p, ++d) construct(d, *a.p); } catch (...) { destroy(nx, d); throw; } return d; }
'''
fs=[]
YS=['struct Y { u32 a; u8 b; u32 c; };','struct Y { E* a; u8 b; E* c; };','struct Y { E* a; bool b; E* c; };','struct Y { int a; bool b; E* c; };']
for c,e,y,t in itertools.product(CP,('~E() { }','~E() throw() { }'),YS,(0,1,2)):
    h=H.replace('    static T* base(',Z+'    static T* base(',1).replace('fn_00c33108','fn_00c326ec').replace(c0,c)
    if t==2: h=h.replace('static void construct(T* p, const T& v) {','static void construct(T* p, const T& v) __asm__("fn_00c2ee04"); static void construct_(T* p, const T& v) {')
    if 1: h=h.replace('void tidy() {','void tidy() __asm__("fn_00c35800"); void tidy_() {')
    fs.append(h+E%e+y+'\nstruct X { Y y; Vec<E> v; };\nextern "C" void fn_%s(X* p, const X& o) { new (p) X(o); }\n'%a)
r=go(a,fs,D=50,out=S+'/h_%s.cpp'%a); print(r[1])

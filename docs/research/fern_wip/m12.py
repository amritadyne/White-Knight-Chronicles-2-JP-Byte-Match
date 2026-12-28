from k3 import *
import os
S=os.environ['S']
print('-----')
fs=[]
TY=[('void*','p','0'),('u32','p','0'),('int','p','0'),('void* volatile','p','0'),('float*','p','0'),('u32','(void*)p','0'),('void**','p','0'),('u16*','p','0')]
CLR=['~H() { if (p) fn_00bc3a10(V); p = 0; }','~H() { if (p) fn_00bc3a10(V); reset(); } void reset() { p = 0; }','~H() { set(0); } void set(Y q) { if (p) fn_00bc3a10(V); p = q; }','~H() { *this = H(0); } H(Y q) : p(q) {}','~H() { if (p) fn_00bc3a10(V); Y z = 0; p = z; }','~H() { fr(p); p = 0; } static void fr(Y q) { if (q) fn_00bc3a10(W); }','~H() { fr(p); } static void fr(Y& q) { if (q) fn_00bc3a10(W); q = 0; }','~H() { Y q = p; if (q) fn_00bc3a10(W); p = 0; }','~H() { fr(&p); } static void fr(Y* q) { if (*q) fn_00bc3a10(Q); *q = 0; }','~H() { H* t = this; if (t->p) fn_00bc3a10(V); t->p = 0; }','~H() { fr(); p = 0; } void fr() { if (p) fn_00bc3a10(V); }','~H() { if (p) { fn_00bc3a10(V); } else { } p = 0; }','~H() { if (p != 0) fn_00bc3a10(get()); p = 0; } Y get() const { return p; }']
AR=['void*','long','u32']
for (t,v,z),c,ar,m,tm in itertools.product(TY,CLR,AR,('H a, b; char d[12]; H e;','H a; H b; u32 d[3]; H e;'),(0,1)):
    x=c.replace('get())','get())')
    x=x.replace('W','(%s)q'%ar).replace('Q)','(%s)*q)'%ar).replace('V','(%s)p'%ar).replace('Y',t)
    cl='struct H { %s p; %s };'%(t,x)
    if tm:
        cl='template <class K> '+cl; m=m.replace('H a, b','H<char> a; H<int> b').replace('H a; H b','H<char> a; H<int> b').replace('H e','H<short> e')
    if '*this = ' in cl: cl=cl.replace('H(','H(').replace('~H()','~H()')
    fs.append(W+'extern "C" void fn_00bc3a10(%s);\n%s\nstruct B0 { virtual void k(); virtual ~B0() { } };\nstruct B : B0 { virtual ~B() { } };\nstruct T : B { u16 sz; u16 q; char c[80]; %s virtual ~T(); };\nT::~T() { }\n'%(ar,cl,m))
fs=[x for x in fs if '*this' not in x]
r=go('00bdb3ac',fs,D=40,sym='_ZN1TD1Ev',out=S+'/h_00bdb3ac.cpp'); print(r[3])

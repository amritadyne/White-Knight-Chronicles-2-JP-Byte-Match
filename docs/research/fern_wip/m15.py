from k3 import *
import os
S=os.environ['S']
print('-----')
CM='// Destructor of a buffered worker object: its own buffer, then the base\'s thread handle.\n'
fs=[]
X='''extern "C" { void fn_010565d4(void*); void fn_010591e8(void*); void fn_010593e8(void*); void fn_010593a8(void*); }
void operator delete(void* p) throw() __asm__("fn_01056574");
RR
struct B : R { char c[10620]; char m[1348]; void* run; void* th; char* buf; int q[2]; bool on; WW virtual ~B() { @D } };
struct @ : B { virtual ~@(); };
@::~@() { if (buf) { fn_010565d4(buf); buf = 0; } }
'''
R0='struct R0 { virtual void k(); virtual ~R0() { } };\n'
RR=[R0+'struct R : R0 { virtual ~R() { } };',R0+'struct R : R0 { };','struct Q0 { virtual void k(); virtual ~Q0() { } };\nstruct R0 : Q0 { virtual ~R0() { } };\nstruct R : R0 { virtual ~R() { } };','struct Q0 { virtual void k(); virtual ~Q0() { } };\nstruct R0 : Q0 { };\nstruct R : R0 { };',R0+'struct R : R0 { virtual void m() = 0; virtual ~R() { } };','struct Q0 { ~Q0() { } };\nstruct R0 : Q0 { virtual void k(); virtual ~R0() { } };\nstruct R : R0 { virtual ~R() { } };']
W1=['if (run) fn_010591e8(m);','if (run) lk();','if (isRun()) fn_010591e8(m);','if (run != 0) fn_010591e8(m);','jn();']
W2=['if (th) { fn_010593e8(th); fn_010593a8(th); th = 0; }','cl();','dl(th);','if (th) { fn_010593e8(th); fn_010593a8(th); } th = 0;','if (th) { de(th); fn_010593a8(th); th = 0; }','if (get()) { fn_010593e8(get()); fn_010593a8(get()); th = 0; }','dp(th);']
WW='void lk() { fn_010591e8(m); } bool isRun() const { return run != 0; } void jn() { if (run) fn_010591e8(m); } void cl() { if (th) { fn_010593e8(th); fn_010593a8(th); th = 0; } } static void de(void* p) { fn_010593e8(p); } static void dl(void*& p) { if (p) { fn_010593e8(p); fn_010593a8(p); p = 0; } } void* get() const { return th; } static void dp(void*& p) { if (p) { de(p); fn_010593a8(p); p = 0; } }'
for r,a,b,d in itertools.product(RR,W1,W2,('on = false; @1 @2','stop();','st2();')):
    w=WW+' void stop() { on = false; %s %s }'%(a,b)+' void st2() { stop(); }'
    fs.append(W+X.replace('WW',w).replace('@D',d).replace('@1',a).replace('@2',b).replace('RR',r))
for a,sy in (('00bd4a28','_ZN%d@D1Ev'),('00bd48d4','_ZN%d@D0Ev')):
    n='obj_'+a
    r=go(a,[x.replace('@',n) for x in fs],D=30,sym=(sy%len(n)).replace('@',n),out=S+'/h_%s.cpp'%a)
    if r[0]==0: open(S+'/q3/%s_%s.cpp'%('sg',a),'w').write(CM+r[3])

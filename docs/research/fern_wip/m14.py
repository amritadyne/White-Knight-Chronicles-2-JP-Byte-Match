from k3 import *
import os
S=os.environ['S']
print('-----')
CM='// Destructor of a buffered worker object: its own buffer, then the base\'s thread handle.\n'
fs=[]
X='''extern "C" { void fn_010565d4(void*); void fn_010591e8(void*); void fn_010593e8(void*); void fn_010593a8(void*); }
void operator delete(void* p) throw() __asm__("fn_01056574");
RR
struct B : R { char c[10620]; char m[1348]; void* run; void* th; char* buf; int q[2]; bool on; void stop() { @S } virtual ~B() { @D } };
struct @ : B { virtual ~@(); };
@::~@() { if (buf) { fn_010565d4(buf); buf = 0; } }
'''
P=['if (run) fn_010591e8(m); if (th) { fn_010593e8(th); fn_010593a8(th); th = 0; }','if (run) { fn_010591e8(m); } if (th) { fn_010593e8(th); fn_010593a8(th); } th = 0;']
RR=['struct R { virtual void k(); virtual ~R() { } };','struct R0 { virtual void k(); virtual ~R0() { } };\nstruct R : R0 { virtual ~R() { } };','struct R0 { virtual void k(); virtual ~R0() { } };\nstruct R : R0 { };','struct E { };\nstruct R : E { virtual void k(); virtual ~R() { } };','struct R0 { virtual void k(); ~R0() { } };\nstruct R { R0 r; virtual void k(); virtual ~R() { } };']
RR+=['struct R0;\nstruct R1 { ~R1() { } };\nstruct R : R1 { virtual void k(); virtual ~R() { } };']
for p,d,r in itertools.product(P,('on = false; stop();','stop();','on = 0; @S'),RR):
    q=p if d!='stop();' else 'on = 0; '+p
    fs.append(W+X.replace('@S',q,1).replace('@D',d).replace('@S',p).replace('RR',r))
for a,sy in (('00bd4a28','_ZN%d@D1Ev'),('00bd48d4','_ZN%d@D0Ev')):
  for fl in (['-O2'],['-O2','-fno-strict-aliasing']):
    n='obj_'+a
    r=go(a,[x.replace('@',n) for x in fs],D=40 if len(fl)==1 else 5,fl=fl,sym=(sy%len(n)).replace('@',n),out=S+'/h_%s.cpp'%a)
    if r[0]==0: open(S+'/q3/%s_%s.cpp'%('sg' if len(fl)==1 else 'sn',a),'w').write(CM+r[3])

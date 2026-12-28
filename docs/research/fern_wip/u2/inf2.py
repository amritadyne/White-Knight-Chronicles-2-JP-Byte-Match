import sys; C7=sys.argv[1:]; sys.argv=['x','1']
import itertools; from fz import *; import fv
a='00c0bee0'; s0=open(C7[0]).read(); T=bat.target(a); i=s0.index('struct resource_ref {'); j=s0.index('};',i)+2
A='a = o.a; b = o.b; c = o.c; d = o.d; q = o.q;'
ST={'o':s0[i:j],'oc':'struct resource_ref { u32 a; u8 b; u8 c; u32 d:1; vector float q; resource_ref() {} resource_ref(const resource_ref& o) { %s } resource_ref& operator=(const resource_ref& o) { %s return *this; } };'%(A,A),
'oi':'struct resource_ref { u32 a; u8 b; u8 c; u32 d:1; vector float q; resource_ref() {} resource_ref(const resource_ref& o) : a(o.a), b(o.b), c(o.c), d(o.d), q(o.q) {} resource_ref& operator=(const resource_ref& o) { %s return *this; } };'%A,
'os':'struct resource_ref { u32 a; u8 b; u8 c; u32 d:1; vector float q; void set(const resource_ref& o) { %s } resource_ref& operator=(const resource_ref& o) { set(o); return *this; } };'%A,
'ov':'struct resource_ref { u32 a; u8 b; u8 c; u32 d:1; vector float q; resource_ref& operator=(resource_ref o) { %s return *this; } };'%A,
'p':'struct resource_ref { u32 a; u8 b; u8 c; u32 d:1; vector float q; void set(const resource_ref& o) { %s } };'%A}
SG='const resource_ref& value, bool grow) {'; assert SG in s0
RZ='resource_ref v = none; return init(group, n, v, grows);'; assert RZ in s0
SGS=[SG,'resource_ref value, bool grow) {']
SS=[]
for pd in ('u32','bool','u8','int'):
    for body in ('none.a = a; none.b = b; none.c = c; none.d = d; none.q = q;','none.a = a; none.b = b; none.c = c; none.q = q; none.d = d;','none.c = c; none.b = b; none.a = a; none.d = d; none.q = q;','none.b = b; none.c = c; none.a = a; none.d = d; none.q = q;'):
        SS.append('u32 a = value.a; u8 b = value.b; u8 c = value.c; %s d = value.d; vector float q = value.q; %s'%(pd,body))
        SS.append('u32 a = value.a; u8 b = value.b; u8 c = value.c; %s d = value.d; %s'%(pd,body.replace('= q;','= value.q;')))
        SS.append('%s d = value.d; u8 c = value.c; u8 b = value.b; u32 a = value.a; %s'%(pd,body.replace('= q;','= value.q;')))
        SS.append('%s d = value.d; %s'%(pd,body.replace('= q;','= value.q;').replace('= a;','= value.a;').replace('= b;','= value.b;').replace('= c;','= value.c;')))
RS7=[RZ,'return init(group, n, none, grows);']
ST={'o':ST['o'],'p':ST['p']}
J=list(itertools.product(ST,SGS,SS,RS7))
def g(z):
    n,(k,sg,ss,rz)=z; s=(s0[:i]+ST[k]+s0[j:]).replace(SG,sg).replace('none = value;',ss,1).replace(RZ,rz)
    r=compf('00bd4e7c',n,s,['-O2'])
    if isinstance(r,str): return (9999,0,0,k)
    d=bat.sc(T,r[1]); u=''.join(r[1][240:300]).count('17,31,31')
    if d<41: open(S+'/inf_%03d.cpp'%d,'w').write(s)
    return (d,len(r[1]),u,k,sg[:20],ss[:15],ss[-88:],rz[:40])
with ThreadPoolExecutor(4) as ex: R=list(ex.map(g,enumerate(J)))
R.sort(key=lambda r:r[0]); print(a,len(T),len(R)); [print(*r) for r in R[:9]]; print('with bits'); [print(*r) for r in [r for r in R if r[2]][:6]]

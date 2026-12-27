import os,re,itertools
t=open(os.environ['S']+'/u2/h1.py').read()
exec(t[:t.index("H=SN+'extern")])
H0=stub('int','stub_00a9c3ac','int')+stub('void','stub_00a9d480','int, int')+stub('void','stub_00a9dde4','int, int')+stub('void','stub_00a9e92c','int, int')
CL=['static inline int cl(int x) { if (x < -128) return -128; if (x > 128) return 128; return x; }',
'static inline int cl(int x) { if (x < -128) return -128; else if (x > 128) return 128; else return x; }',
'static inline int cl(int x, int a, int b) { if (x < a) return a; if (x > b) return b; return x; }',
'static inline int cl(int x) { int q; if (x < -128) q = -128; else { q = x; if (q > 128) q = 128; } return q; }',
'static inline int cl(int x) { int q = -128; if (!(x < -128)) { q = 128; if (x <= 128) q = x; } return q; }',
'static inline int cl(int x) { if (x >= -128) { if (x > 128) return 128; return x; } return -128; }',
'static inline int cl(int x) { switch (x < -128 ? 0 : x > 128 ? 1 : 2) { case 0: return -128; case 1: return 128; } return x; }']
for a,t_ in (('00a9d53c','stub_00a9d480'),('00a9dfcc','stub_00a9dde4'),('00a9ea14','stub_00a9e92c')):
    O=[]
    for c in CL:
        call='cl(x, -128, 128)' if 'int a' in c else 'cl(x)'
        O+=[H0+c+'\nvoid f(int id, int x) { %s(id, stub_00a9c3ac(%s)); }\n// as ._Z1fii %s\n'%(t_,call,a)]
        O+=[H0+c.replace('static inline int cl','static inline int ci')+'\n'+'void f(int id, int x) { int k = stub_00a9c3ac(%s); %s(id, k); }\n// as ._Z1fii %s\n'%(call.replace('cl','ci'),t_,a)]
    O+=[H0+'void f(int id, int x) { if (x < -128) %s(id, stub_00a9c3ac(-128)); else if (x > 128) %s(id, stub_00a9c3ac(128)); else %s(id, stub_00a9c3ac(x)); }\n// as ._Z1fii %s\n'%(t_,t_,t_,a)]
    go(a,O)

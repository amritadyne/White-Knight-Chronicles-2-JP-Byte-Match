from h3 import *
print('-----')
F2=[]
for t9,t10,ts,t3,vol in itertools.product(('u32','int','u64','long'),('u32','u64'),('u32','u64'),('u32','void*'),(0,1,2)):
    q='extern "C" int fn_000a61bc(%s a, u32 b, long n, u32 c, u32 d, u32 e, %s f, %s g, %s h, long z);\nstruct A { u32 z0; int n; u32 z8, zc, m16, m20; %s m24; u32 m28, m32, m36, m40, m44; };\n'%(t3,t9,t10,ts,t3)
    c='fn_000a61bc(a->m24, a->m28, a->n, a->m40, a->m32, a->m36, a->m44, a->m16, a->m20, 0)'
    b=['if (a->n == 0) return 0; %s;'%c,'u32 x = a->m44, y = a->m16; if (a->n == 0) return 0; %s;'%c.replace('a->m44','x').replace('a->m16','y'),'if (a->n == 0) return 0; u32 x = a->m44; u32 y = a->m16; %s;'%c.replace('a->m44','x').replace('a->m16','y')][vol]
    F2.append(q+'extern "C" int @(A* a) { %s }\n'%b)
G('00bddd34',F2,D=20)
fs=[]
W2='struct B { virtual void k(); virtual ~B() { } u32 z; };\n'
for x in ('struct Y : B { virtual ~Y() { } };\n','struct M : B { };\nstruct Y : M { virtual ~Y() { } };\n','struct M : B { };\nstruct N : M { };\nstruct Y : N { virtual ~Y() { } };\n'):
  for y in ('struct E0 { ~E0() { } };\n',''):
    x2=x.replace('B {','B, E0 {',1) if y else x
    fs+=[W2+y+x2+'extern "C" void @(Y* o) { o->Y::~Y(); fn_000f3500(0, o, 8); }\n']
W3='struct B { void** vt; u32 z; ~B() { %s } };\nstruct Y : B { ~Y() { %s } };\n'
for t1,t2 in itertools.product(TR,TR):
    fs.append(W3%(t1%'g_01354f68',(t2%'g_01357b88').replace('B*','Y*'))+'extern "C" void @(Y* o) { o->~Y(); fn_000f3500(0, o, 8); }\n')
    fs.append(W3%(t1%'g_01354f68',(t2%'g_01357b88').replace('B*','Y*'))+'extern "C" void @(Y* o) { u32 q = (u32)o; ((Y*)q)->~Y(); fn_000f3500(0, o, 8); }\n')
G('00c1b99c',fs,D=16)

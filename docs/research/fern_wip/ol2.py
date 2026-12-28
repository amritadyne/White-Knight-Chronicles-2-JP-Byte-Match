from ol import *
Y=[]
A='extern "C" void @(B* b) { b->B::~B(); }'
VT=v
Y+=['struct A : L { virtual void a0(); virtual ~A() { clear(); } }; struct B : A { virtual void b0(); virtual ~B() { } }; '+A,
'struct A : L { virtual void a0(); virtual ~A() { clear(); } }; struct M : A { virtual void m0(); virtual ~M() { } }; struct B : M { virtual void b0(); virtual ~B() { } }; '+A]
W=['*(void***)this = %s;','OListBase* q = this; *(void***)q = %s;','L* q = this; *(void***)q = %s;','void** q = (void**)this; *q = (void*)%s;']
for a,b,c in itertools.product(W,W,W):
    Y.append(v+'struct A : L { ~A() { %s clear(); } }; struct M : A { ~M() { %s } }; struct B : M { ~B() { %s } }; '%(a%'vt_c',b%'vt_b',c%'vt_a')+A)
    Y.append(v+'struct A : L { ~A() { %s clear(); } }; struct B : A { ~B() { { %s } { %s } } }; '%(a%'vt_c',b%'vt_a',c%'vt_b')+A)
Y=[Y[73]]; go('00bd0ef0',Y,D=1)

from ol import *
A='extern "C" void @(B* b) { b->B::~B(); }'
W=['*(void***)this = %s;','OListBase* q = this; *(void***)q = %s;','*(void**)this = %s;','void** q = (void**)this; *q = (void*)%s;','OListBase* const q = this; *(void***)q = %s;','setv(this, %s);']
pre=v+'static inline void setv(void* p, void** x) { *(void***)p = x; }\n'
Y=[]
for a,b,c in itertools.product(W,W,W):
    for hd in ('struct A : L { ~A() { %s clear(); } }; ','struct N : L { ~N() { clear(); } }; struct A : N { ~A() { %s } }; ','struct N : L { void cl() { clear(); } }; struct A : N { ~A() { %s cl(); } }; ','struct A : L { ~A() { %s L* k = this; k->clear(); } }; '):
        Y.append(pre+hd%(a%'vt_c')+'struct M : A { ~M() { %s } }; struct B : M { ~B() { %s } }; '%(b%'vt_b',c%'vt_a')+A)
        Y.append(pre+hd%(a%'vt_c')+'struct B : A { ~B() { { %s } { %s } } }; '%(b%'vt_a',c%'vt_b')+A)
        Y.append(pre+hd%(a%'vt_c')+'struct M : A { ~M() { %s } }; struct M2 : M { }; struct B : M2 { ~B() { %s } }; '%(b%'vt_b',c%'vt_a')+A)
go('00bd0ef0',Y)

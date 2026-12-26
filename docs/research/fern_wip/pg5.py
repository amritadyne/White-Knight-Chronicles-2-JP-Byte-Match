import pg4
from pg4 import *
h='struct D;\n'+X('00ae7210','void fn_00ae6c50(D*)')
E='\n// as ._ZN1DC1Ev 0'
W=[
 'struct B { virtual void v0(); virtual ~B() {} }; struct D : B { int f; virtual void v0(); D(); }; D::D() : f(-1) { fn_00ae6c50(this); }',
 'struct B { virtual void v0(); virtual ~B() {} int f; B() : f(-1) {} }; struct D : B { virtual void v0(); D(); }; D::D() { fn_00ae6c50(this); }',
 'struct B { virtual void v0(); virtual ~B() {} int f; void s(int x) { f = x; } }; struct D : B { virtual void v0(); D(); }; D::D() { s(-1); fn_00ae6c50(this); }',
 'struct B { virtual void v0(); virtual ~B() {} int f; void s() { f = -1; fn_00ae6c50((D*)this); } }; struct D : B { virtual void v0(); D(); }; D::D() { s(); }',
 'struct B { virtual void v0(); virtual ~B() {} int f; }; struct D : B { virtual void v0(); D(); void in() { f = -1; fn_00ae6c50(this); } }; D::D() { in(); }',
 'struct B { virtual void v0(); virtual ~B() {} int f; }; struct D : B { virtual void v0(); D() { f = -1; fn_00ae6c50(this); } }; struct E : D { E(); }; E::E() {}\n// as ._ZN1EC1Ev 0',
 'struct B { virtual void v0(); virtual ~B() {} int f; }; struct D : B { virtual void v0(); D() { f = -1; fn_00ae6c50(this); } }; extern "C" void* fn_x(); void f(void* p) { new (p) D; }\n// as ._Z1fPv 0',
]
if __name__=='__main__':
    import subprocess
    for i,w in enumerate(W):
        open(f'build/try/w{i}.cpp','w').write('#include "wkc2.h"\nextern "C" void stub_any();\ninline void* operator new(__SIZE_TYPE__, void* p) { return p; }\n'+h+w+('' if '// as' in w else '\n// as ._ZN1DC1Ev 0').replace(' 0','')+'\n')

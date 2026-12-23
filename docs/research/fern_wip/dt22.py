from dt17 import *
RR=R+'''template <int N> struct RefI {
    RefBlock<N>* p;
    void free() { if (p) { ref_dec(&p->n); if (ref_get(&p->n) == 0) delete p; p = 0; } }
    RefI() { p = 0; }
    ~RefI() { free(); }
};
'''
if __name__=='__main__':
 D('00c1b6f4',RR+'struct Bs { virtual ~Bs() {} };\nstruct M : Bs { };\nstruct D : M { int a; RefI<2> r[4]; virtual ~D(); };\nD::~D() {}\n',D1)
 D('0068ec40',RR+F('0068e848','void','void*')+'struct D { virtual ~D(); char q[144]; int a; RefI<2> r; D(); };\nD::D() { a = 0; fn_0068e848(this); }\n','._ZN1DC1Ev')
 AR='struct P { u32* p; ~P() { if (p) { fn_00032f00(*p); p = 0; } } };\n'
 AR2='struct P { u32* p; void free() { if (p) { fn_00032f00(*p); p = 0; } } ~P() { free(); } };\n'
 for a in (AR,AR2):
  for m in ('struct D : Bs { P a[16]; virtual ~D(); };\n','struct M : Bs { };\nstruct D : M { P a[16]; virtual ~D(); };\n','struct Y : RefBase { P a[16]; };\nstruct D : Bs { Y a; virtual ~D(); };\n'):
   D('002019e4',R+F('00032f00','void','u32')+F('002016f8','void','void*')+BS('00032ff0','char q[92]; ')+a+m+'D::~D() { fn_002016f8(this); }\n',D0)

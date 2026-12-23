from dt1 import *
PT=EX('00bc3740')+'struct Ptr { void* p; ~Ptr() { if (p) { fn_00bc3740(p); p = 0; } } };\n'
for a,n in (('004d285c',3088),('004d2948',8)):
    D(a,PT+BS('000c3960',f'char q[{n}]; ')+'struct D : Bs { Ptr a, b; virtual ~D(); };\nD::~D() {}\n')

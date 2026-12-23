from hdr import *
P0='struct P { char p[96]; vm_mat4 m; }; struct T { char p[16]; P* f_10; char q[12]; vm_mat4 a; vm_mat4 b; };\n'
src={0xb69b78:P0+'void fn_00b69b78(T* t) { t->b = t->f_10 ? t->f_10->m * t->a : t->a; }',
0xbe97a0:'vm_mat4 fn_00be97a0(const vm_mat4& a, const vm_mat4& b) { return a * b; }'}
il='    inline vm_mat4(const vm_mat4& o) : c0(o.c0), c1(o.c1), c2(o.c2), c3(o.c3) {}\n'
run({'base':[],'il':[(A,il)],'noA':[(A,'')],'noB':[(B,'')],'noAB':[(A,''),(B,'')],'ilnoB':[(A,il),(B,'')],'noC':[(C,'')],'noD':[(D,'')],'noCD':[(C,''),(D,'')],'noABCD':[(A,''),(B,''),(C,''),(D,'')],'noACD':[(A,''),(C,''),(D,'')],'noBCD':[(B,''),(C,''),(D,'')],'ilCD':[(A,il),(C,''),(D,'')]},src)

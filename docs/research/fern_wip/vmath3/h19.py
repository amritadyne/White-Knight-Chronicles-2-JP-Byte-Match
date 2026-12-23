from h18 import *
im='static inline void im(hk_mat3* o, hk_mat3& a, const hk_mat3& b) { hk_mat3 t = a; %s }\n'%' '.join('hk_rot_inv_to((&o->c0)[%d], t, %s);'%(i,rf('b',i,(0,2,0)[i])) for i in (2,1,0))
x=G+im+'void fn_00e609b4(char* o, hk_mat3& a, hk_mat3& b, const hk_col& x, const hk_col& y) { hk_mat3 r; vf4 p = nr(x.v), q = nr(y.v); r.c0.v = p; (&r.c0)[1].v = q; r.c2.v = cross3(p, q); im((hk_mat3*)(o + 32), a, r); im((hk_mat3*)(o + 80), b, r); }'
print(E(0xe609b4,{'a':x})); open('build/try/ke/h19.cpp','w').write('#include "wkc2.h"\nextern "C" {\n#include "wkc2_vmath.h"\n'+x+'\n}\n')

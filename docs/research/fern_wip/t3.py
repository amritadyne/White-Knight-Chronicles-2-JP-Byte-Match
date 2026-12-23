import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad')
from t1 import *
H='static inline float xa(vf4 v) { return __builtin_vec_ext_v4sf(v, 0); }\nstatic inline float xb(vf4 v) { float f = __builtin_vec_ext_v4sf(v, 0); return f; }\nstatic inline float xc(vf4 v) { return *(float*)&v; }\nstatic inline float xd(vf4 v) { union { vf4 v; float f[4]; } u; u.v = v; return u.f[0]; }\nstatic inline float xe(const vf4& v) { return vec_extract(v, 0); }\nstatic inline float xf(vf4 v) { vf4 t = v; return vec_extract(t, 0); }\n'
for a in (0x53c2a0,0x53d610):
    t=open(f'build/try/kc/s_{a:08x}.cpp').read(); D={'0':t}
    t2=t.replace('#include "wkc2_vmath.h"\n','#include "wkc2_vmath.h"\n'+H)
    for x in 'abcdef': D[x]=re.sub(r'vec_extract\((sqrtf4\(dot3\(\w+, \w+\)\)|dot3\(\w+, \w+\)|\w+), 0\)(?=\)|;|,)',rf'x{x}(\1)',t2.split('fn_',1)[0]+'fn_'+t2.split('fn_',1)[1])
    print(D['a'][-900:] if a==0x53d610 else ''); print(run(a,D))

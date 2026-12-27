import os,bat,itertools,re
exec(open(os.environ['S']+'/u2/a1.py').read().split("X('00a79240'")[0])
D=D0+'extern "C" float fn_00a78040(float, float);\n'
KC=dict(TP='40c90fdb',TI='3f22f983',R1='bfc90fda',R2='b3a22169')
O=[]
H='float g; switch (fn_00a791d4(&x)) { case 0: if (n) return 1.0f; case 2: return x; case 1: fn_00a79240(0x20000000); return nan_.f; default: if (x < -40.7 || 40.7 < x) x = fn_00a78040(x, TP); g = x * TI; long q = (int)(0.0f < g ? g + 0.5f : g - 0.5f); NN g = (x + (float)q * R1) + (float)q * R2; if (-eps_.f < g && g < eps_.f) { if (n & 1) g = 1.0f; } else { float z = g * g; if (n & 1) { CC } else { SS } } return n & 2 ? -g : g; }'
for nn,c,s in itertools.product(['n += q & 3;','n = (q & 3) + n;'],['g = ((z * A0 + A1) * z - A2) * z + 1.0f;','g *= g; g = ((A0 * g + A1) * g - A2) * g + 1.0f;'],['g = ((z * B0 + B1) * z - B2) * (g * z) + g;','g += g * z * ((z * B0 + B1) * z - B2);']):
    O.append(H.replace('NN',nn).replace('CC',c).replace('SS',s))
KC.update(A0='bab24993',A1='3d2aa036',A2='3effffdf',B0='b94c8c6e',B1='3c088342',B2='3e2aaaa1')
O=[o.replace('case 0: if (n) return 1.0f; case 2: return x;',c) for o in O for c in ('case 0: if (n) return 1.0f; case 2: return x;','case 0: return n ? 1.0f : x; case 2: return x;','case 2: return x; case 0: return n ? 1.0f : x;')]
for sg,m in (('float f(float x, u32 n)','_Z1ffj'),('float f(float x, int n)','_Z1ffi')): X('00a7965c',sg,m,O,**KC)

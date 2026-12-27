import os,bat,itertools,re
exec(open(os.environ['S']+'/u2/a1.py').read().split("X('00a79240'")[0])
D=D0+'extern "C" float fn_00a78040(float, float);\n'
O=[]
H='float g; switch (fn_00a791d4(&x)) { case 2: case 0: return x; case 1: fn_00a79240(0x20000000); return nan_.f; default: if (x < -40.7 || 40.7 < x) x = fn_00a78040(x, TP); g = x * TI; long q = (int)(0.0f < g ? g + 0.5f : g - 0.5f); g = (x + (float)q * R1) + (float)q * R2; if (-eps_.f < g && g < eps_.f) return q & 1 ? -1.0f / g : g; '
for b in ['float z = g * g; float w = (z * Q0 - Q1) * z + 1.0f; g = g * z * P0 + g; return q & 1 ? -w / g : g / w;','float z = g * g; float w = 1.0f + (z * Q0 - Q1) * z; g += g * z * P0; return q & 1 ? -w / g : g / w;','float z = g * g; float w = (z * Q0 - Q1) * z + 1.0f; float h = g * z * P0 + g; return q & 1 ? -w / h : h / w;']: O.append(H+b+' }')
KC=dict(TP='40c90fdb',TI='3f22f983',R1='bfc90fda',R2='b3a22169')
X('00a78c70','float f(float x)','_Z1ff',O,Q0='3c1f166d',Q1='3edbb51e',P0='bdc42983',**KC)
O=[]
H='float g; switch (fn_00a791d4(&x)) { case 0: if (n) return 1.0f; case 2: return x; case 1: fn_00a79240(0x20000000); return nan_.f; default: if (x < -40.7 || 40.7 < x) x = fn_00a78040(x, TP); g = x * TI; long q = (int)(0.0f < g ? g + 0.5f : g - 0.5f); NN g = (x + (float)q * R1) + (float)q * R2; if (-eps_.f < g && g < eps_.f) { if (n & 1) g = 1.0f; } else if (n & 1) { CC } else { SS } return n & 2 ? -g : g; }'
for nn,c,s in itertools.product(['n += q & 3;','n = (q & 3) + n;'],['float z = g * g; g = ((z * A0 + A1) * z - A2) * z + 1.0f;','g *= g; g = ((A0 * g + A1) * g - A2) * g + 1.0f;'],['float z = g * g; g = ((z * B0 + B1) * z - B2) * (g * z) + g;','float z = g * g; g += g * z * ((z * B0 + B1) * z - B2);']):
    O.append(H.replace('NN',nn).replace('CC',c).replace('SS',s))
KC.update(A0='bab24993',A1='3d2aa036',A2='3effffdf',B0='b94c8c6e',B1='3c088342',B2='3e2aaaa1')
O=[o.replace('case 0: if (n) return 1.0f; case 2: return x;',c) for o in O for c in ('case 0: if (n) return 1.0f; case 2: return x;','case 0: return n ? 1.0f : x; case 2: return x;','case 2: return x; case 0: return n ? 1.0f : x;')]
for sg,m in (('float f(float x, u32 n)','_Z1ffj'),('float f(float x, int n)','_Z1ffi')): X('00a7965c',sg,m,O,**KC)
# log
O=[]
H='short xc; switch (fn_00bcdd00(&xc, &x)) { case 2: return x; case 0: fn_00a79240(0x4000000); return -inf_.f; case 1: if (!sg2(x)) return x; default: if (sg2(x)) { fn_00a79240(0x20000000); return nan_.f; } '
for a,z,w,l in itertools.product(['if (x < HR) { x += x; --xc; }'],['float y = x - 1.0f; float t = y / (x + 1.0f); float z = t * t; z = y - z * ((z * L0 + L1) * z + L2); ','float y = x - 1.0f; float t = y / (x + 1.0f); float z = t * t; z *= (z * L0 + L1) * z + L2; z = y - z; '],['float w = t * z; float e = xc;','float e = xc; float w = t * z;'],['if (n == 0) return e * M1 + (y - (e * M0 + w));','if (n == 0) return (y - (w + e * M0)) + e * M1;']):
    for l2,l3 in itertools.product(['if (0 < n) return e * N0 + (y * N1 + (y * N2 - (w * N3 + e * N4)));'],['return e + (y * K0 + (y * K1 + w * K2));','return (y * K0 + (y * K1 - w * -K2)) + e;']):
        O.append(H+a+z+w+l+l2+l3+' }')
K=dict(HR='3f3504f3',L0='3e990215',L1='3eccae11',L2='3f2aaac0',M0='b3fbe8e8',M1='3f317216',N4='b3a13ef4',N3='3ede5bd9',N2='32a93728',N1='3ede5bd8',N0='3e9a2098',K2='bfb8aa3b',K1='32a57060',K0='3fb8aa3b')
X('00a79460','float f(float x, int n)','_Z1ffi',O,**K)

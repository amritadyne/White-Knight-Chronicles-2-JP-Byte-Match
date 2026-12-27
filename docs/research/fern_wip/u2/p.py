import os,bat,itertools,re
exec(open(os.environ['S']+'/u2/o.py').read().split("G('00a791d4'")[0])
import struct
def fl(h): return repr(struct.unpack('>f',bytes.fromhex(h))[0])+'f'
at=[]
for main,cond in itertools.product(['const float g = x * x; x = (x + x * g * P5) / (1.0f + g * (C8 + g * C9));'],['if (-e.f <= x && x <= e.f) ; else','if (!(-e.f <= x && x <= e.f))','if (x < -e.f || e.f < x)','if (e.f < x || x < -e.f)']):
    b='if (KA < x) { x = (x * KB - 1.0f) / (KB + x); i |= 1; } '+cond+' { '+main+' } if (i & 2) x = -x; x += t[i & 7]; if (i & 8) x = -x; return x;'
    for k,v in dict(KA=fl('3e8930a3'),KB=fl('3fddb3d7'),C9=fl('3da9942b'),C8=fl('3f592ab8'),P5=fl('3f03d56a')).items(): b=b.replace(k,v)
    at.append(b)
G('00a79020','union Fc { u16 w[2]; float f; }; extern Fc e; extern const float t[8];\n','float f(float x, u32 i)','_Z1ffj',at)
G('00a79998','','int f(u32* p)','_Z1fPj',['union { double d; u64 u; } v; __asm__ ("mffs %0" : "=f"(v.d)); *p = v.u; return 0;','double d; __asm__ ("mffs %0" : "=f"(d)); *p = *(u64*)&d; return 0;','union { double d; u64 u; } v; v.d = __builtin_mffs(); *p = v.u; return 0;','union { double d; u32 u[2]; } v; __asm__ ("mffs %0" : "=f"(v.d)); *p = v.u[1]; return 0;'])
G('00a79998','static inline int g(u32* p) { union { double d; u64 u; } v; __asm__ volatile ("mffs %0" : "=f"(v.d)); *p = v.u; return 0; }\nstatic inline u64 h() { union { double d; u64 u; } v; __asm__ volatile ("mffs %0" : "=f"(v.d)); return v.u; }\n','int f(u32* p)','_Z1fPj',['return g(p);','*p = h(); return 0;','*p = (u32)h(); return 0;','u32 k = h(); *p = k; return 0;'])
D='extern "C" { short stub_00a791d4_(float*); float fn_00a79240(int); float fn_00a79020(float, u16); short fn_00a791d4(float*); short fn_00a792f0(float*, float, short); }\nunion Fc { u16 w[2]; float f; }; extern Fc nan_, inf_;\n'
hp=fl('3fc90fdb')
G('00a77a18',D,'float f(float x)','_Z1ff',[y.replace('HP',hp) for y in [
 'switch (fn_00a791d4(&x)) { case 2: case 0: return x; case 1: return ((u16*)&x)[0] & 0x8000 ? -HP : HP; default: { u16 i = 0; if (x < 0.0f) { x = -x; i = 8; } if (1.0f < x) { x = 1.0f / x; i ^= 2; } return fn_00a79020(x, i); } }',
 'switch (fn_00a791d4(&x)) { case 2: case 0: return x; case 1: return ((u16*)&x)[0] & 0x8000 ? -HP : HP; default: { u32 i = 0; if (x < 0.0f) { x = -x; i = 8; } if (1.0f < x) { x = 1.0f / x; i ^= 2; } return fn_00a79020(x, i); } }',
 'u16 i; switch (fn_00a791d4(&x)) { case 2: case 0: return x; case 1: return ((u16*)&x)[0] & 0x8000 ? -HP : HP; default: if (x < 0.0f) { x = -x; i = 8; } else i = 0; if (1.0f < x) { x = 1.0f / x; i ^= 2; } return fn_00a79020(x, i); }']])
O=[]
for a,b in itertools.product(['case 0: return 1.0f;','case 0: x = 1.0f; return x;'],['((u16*)&x)[0] & 0x8000 ? 0.0f : x']):
    O.append('switch (fn_00a791d4(&x)) { case 2: return x; case 1: return %s; %s default: switch (fn_00a792f0(&x, 1.0f, 0)) { case 0: fn_00a79240(0x8000000); break; case 1: fn_00a79240(0x10000000); break; } return x; }'%(b,a))
    O.append('switch (fn_00a791d4(&x)) { case 2: return x; case 1: return %s; %s default: { short e = fn_00a792f0(&x, 1.0f, 0); if (e == 0) fn_00a79240(0x8000000); else if (e == 1) fn_00a79240(0x10000000); return x; } }'%(b,a))
G('00a77b70',D,'float f(float x)','_Z1ff',O)
O=[]
for u,bb in itertools.product(['u32','u16','int'],['x <= 0.70710677f ? 1 : 0']):
    O.append('u32 i; if (x != x) return x; if (x < 0.0f) { x = -x; i = 4; } else i = 2; if (x <= RT) { x = fn_00a79020(x / __builtin_sqrtf((1.0f - x) * (1.0f + x)), i & 6); } else { i = (i ^ 2) & 6; if (x <= 1.0f) x = fn_00a79020(__builtin_sqrtf((1.0f - x) * x + (1.0f - x)) / x, i); else { fn_00a79240(0x20000000); x = nan_.f; } } return x;'.replace('RT',fl('3f3504f3')).replace('u32 i',u+' i'))
G('00a77688',D,'float f(float x)','_Z1ff',O)

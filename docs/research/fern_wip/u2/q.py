import os,bat,itertools,re
exec(open(os.environ['S']+'/u2/p.py').read().split("at=[]")[0])
hp=fl('3fc90fdb')
D='''union Fv { u16 w[2]; float f; u32 u; struct { u16 s : 1, r : 15; } b; };
extern "C" { float fn_00a79240(int); float fn_00a79020(float, u16); short fn_00a791d4(float*); short fn_00a792f0(float*, float, short); }
extern Fv nan_, inf_;
static inline int sg1(float x) { Fv v; v.f = x; return v.w[0] & 0x8000; }
static inline int sg2(float x) { Fv v; v.f = x; return (v.u >> 16) & 0x8000; }
static inline int sg3(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline bool sg4(const float& x) { return (((const u16*)&x)[0] & 0x8000) != 0; }
static inline int sg5(const float* x) { return ((const u16*)x)[0] & 0x8000; }
static inline int sg6(const float& x) { return ((const Fv&)x).w[0] & 0x8000; }
static inline int sg7(const float& x) { return ((const Fv&)x).w[0] >> 15; }
static inline int sg8(const float& x) { return ((const Fv&)x).b.s; }
static inline int sg9(float x) { Fv v; v.f = x; return v.u & 0x80000000; }
static inline int sga(float x) { Fv v; v.f = x; return v.b.s; }
static inline int sgb(float x) { u32 u = *(u32*)&x; return (u >> 16) & 0x8000; }
'''
SG=['sg1(x)','sg2(x)','sg3(x)','sg4(x)','sg5(&x)','sg6(x)','sg7(x)','sg8(x)','sg9(x)','sga(x)','sgb(x)','(((u16*)&x)[0] & 0x8000)','((Fv*)&x)->w[0] >> 15','((Fv*)&x)->b.s']
O=[]
for s,i,o in itertools.product(SG,['u16','u32'],['case 2: case 0: return x; ','case 0: case 2: return x; ']):
    O.append(('switch (fn_00a791d4(&x)) { '+o+'case 1: return SS ? -HP : HP; default: { II i = 0; if (x < 0.0f) { x = -x; i = 8; } if (1.0f < x) { x = 1.0f / x; i ^= 2; } return fn_00a79020(x, i); } }').replace('HP',hp).replace('SS',s).replace('II',i))
G('00a77a18',D,'float f(float x)','_Z1ff',O)
O=[]
for s,z in itertools.product(SG,['return SS ? 0.0f : x;','if (SS) return 0.0f; return x;','if (!SS) return x; return 0.0f;']):
    O.append(('switch (fn_00a791d4(&x)) { case 2: return x; case 1: '+z+' case 0: return 1.0f; default: switch (fn_00a792f0(&x, 1.0f, 0)) { case 0: fn_00a79240(0x8000000); break; case 1: fn_00a79240(0x10000000); break; } return x; }').replace('SS',s))
G('00a77b70',D,'float f(float x)','_Z1ff',O)

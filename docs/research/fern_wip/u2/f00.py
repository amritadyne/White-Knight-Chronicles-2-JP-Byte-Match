exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
import itertools
def GD(t,n,ini='{1}'): return ('extern "C" { extern %s %s; }\n'%(t,n),'%s %s = %s;\n'%(t,n,ini))
def go(a,sg,m,O,ret,w=500):
    try: G(a,sg,m,O,ret,w=w)
    except Exception as e: print(a,'ERR',e)
def sf(ret,n,args): return (('fn_'+n,'extern "C" %s fn_%s(%s);\n'%(ret,n,args)),('stub_'+n,stub(ret,'stub_'+n,args)))
PR_='struct Pp { int a, b; };\n'
BS='struct Bs { void* m_0; int m_4; int z[%d]; int m_64, m_68; };\n'
PV='struct Pv { void* p; int n; };\n'

DV='struct Dv { int z[2]; int m_8; int m_12; int y[4]; int m_32; };\n'
def FT(off,args): return 'struct Ft { int z[%d]; u32 (*m_f)(%s); }; extern "C" { extern Ft* g_0153165c_; }\n'%(off//4,args)
IN=stub('int','stub_00a3ca28','Dv*')
QQ='struct Qq { int m_0, m_4; void* m_8; int m_12; void* m_16; int m_20, m_24; };\n'
GT='struct T14 { int a[14]; }; struct Gt { int m_0; void* m_4; void (*m_8)(u64, int); int m_12; T14 m_16; int y0[2]; char m_80[548]; int m_628; }; '
FP='struct Ft { u32 (*m_0)(); void (*m_4)(); }; extern "C" { extern Ft* g_0153165c_; void* fn_00bc80a0(void*, int, u32); void* memset(void*, int, u32); }\n'
v0=lambda r,n: stub(r,'stub_'+n,'')
TB='struct En { u16 a, b; }; struct Tb { int m_0; u32 m_4; En* m_8; };\n'+stub('void','stub_00a4516c','Tb**')
CN='struct Vf { u32 (*m_0)(void*, int, u16, u8*, int, int); }; struct Cn { int z[2]; int m_8; int z1[13]; u8 m_64; char y1[43]; int m_108, m_112; int y2; void* m_120; int y3[5]; u32 (*m_144)(void*, int, %s, u8*, int, int); };\n'
E='extern "C" { u32 fn_00a2e6f8(u32); u32 fn_00a32a04(); u32 fn_00a329c8(); }\nstatic inline u32 g1() { return fn_00a2e6f8(fn_00a32a04()); }\nstatic inline u32 g2() { return fn_00a2e6f8(fn_00a329c8()); }\n'
GX='struct Gx { char z[4228]; u32 m_4228; }; extern "C" { extern Gx* g_014313c0_[]; }\n'
GS='struct Pr { u32 a, b; }; struct E16 { char z[16]; }; struct Cf { char m_0[256]; u8 m_256; char y[15]; void (*m_272)(E16*); }; struct L3 { char b[256]; u32 m_256[2]; void (*m_264)(void*); }; struct Gs { char z[1408]; char m_1408[256]; void (*m_1664)(E16*); E16 m_1668[16]; u32 m_1924, m_1928; }; '
EX='extern "C" { void fn_00bc80a0(void*, int, u32); void fn_00bc8af0(void*, const void*, u32); void fn_00a3cfac(u32*, const u8*); u32 fn_00a3e2c0(L3*); void fn_00a3224c(void*); u32 fn_00a2e6f8(u32); void fn_00a3cf08(E16*, %s); }\n'
MT='struct Mt { u8 m_0; int m_4; u32 m_8; int m_12; u32* m_16; };\n'

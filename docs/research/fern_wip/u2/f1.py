exec(open(__import__('os').environ['S']+'/u2/f00.py').read())
import itertools,random,re
U=lambda n,a,t='u32': stub(t,'stub_'+n,a)
X=lambda t,n,a: 'extern "C" %s fn_%s(%s);\n'%(t,n,a)
T0='struct En { u16 a, b; }; struct Tb { int m_0; u32 m_4; En* m_8; };\n'
CN='struct Ad { u32 a, b, c; }; struct Cn { u32 m_0; int z1; int m_8; int z2[14]; void* m_68; int z3[2]; void (*m_80)(void*, u16, const u8*, u32); void (*m_84)(void*, int); int z4[2]; void (*m_96)(void*, u16, Ad*, int); int z5[5]; void* m_120; int z6[2]; int (*m_132)(u32, void*); void (*m_136)(u32, int); int (*m_140)(u32, void*); int z7[2]; u32 (*m_152)(void*, int, u16, void*, int); int z8[3]; int (*m_168)(void*); };\n'
R8=X('void','00a401d8','const u8*, u16*')+X('void','00a402dc','const u8*, u32*')+U('00a49414','u32','int')+X('void','00a40114','u8*, u8')+X('void','00a401b4','u8*, u16')
LK=U('00a4a400','')+stub('void','stub_00a4a448','')+U('00a4957c','u32','Cn*')
MV='struct Mv { u32 v; u32 l; void* p; u32 pl; }; struct Ms { void* a; u32 b; void* c; u32 d; int z[12]; u32 tot; u32 cnt; };\n'
def mv(a,b,c,h): return CN.replace('void* m_120','%s m_120'%h).replace('(*m_152)(void*','(*m_152)(%s'%h.replace('struct ',''))+R8+LK+'struct Ms { %s a; %s b; %s c; %s d; int z[12]; %s tot; %s cnt; };\n'%(a,b,c,b,b,b)
def hh(*t): return 'struct Ty; '+mv(*t).replace('struct Ty* m','Ty* m').replace('(*m_152)(void*','(*m_152)(Ty*')
R8b=R8
SY='struct Tt; struct Sy { u32 m_0; int m_4; int m_8; int y[14]; void* m_68; int m_72; void (*m_76)(void*, u16, u64); int x[5]; u32 m_100; u32 m_104; %s m_108; u32 m_116; Tt* m_120; };\n'
R8=X('void','00a401d8','const u8*, u16*')+X('void','00a402dc','const u8*, u32*')+X('void','00a40130','const u8*, u8*')
IN5=stub('int','stub_00a5265c','Tt*')
AD='struct Ad { u32 a, b; }; '
R8,R8b=R8b,R8
def A(*a):
 try: go(*a)
 except Exception as e: print(a[0],'EXC',repr(e)[:200])
gb='struct Bk { void (*m_0)(int, u32); int m_4; u8 m_8; void* m_12; int* m_16; u32 m_20, m_24; void* m_28; Fd* m_32; int m_36; void* m_40; u32 m_44; u8 m_48; int y[5]; void* m_72; };'

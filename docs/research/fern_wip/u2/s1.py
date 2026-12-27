import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/r1.py').read(); T1r=t; exec(t[:t.index("H=base\n")]); t=T1r
SC='static inline void sc1(int k, u32 a) { register u32 r3 __asm__("3") = a; register u32 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); }\n'
E0='extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);\n'
def LOG(f,l,fmt,*a): return 'if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/%s", %d, "%s"%s);'%(f,l,fmt,''.join(', '+x for x in a))
H='typedef long long s64; typedef unsigned long long u64;\n'
E1='typedef long long s64; typedef unsigned long long u64;\n'
H=stub('int','stub_00a88558','')+'extern "C" void fn_00a935d8(float);\n'
E('00a88660','int w','i',['int r; while ((r = stub_00a88558()) != 0) { if (!w) break; fn_00a935d8(0.0001f); } return r;','for (;;) { int r = stub_00a88558(); if (r == 0 || w == 0) return r; fn_00a935d8(0.0001f); }','int r = stub_00a88558(); while (r != 0 && w) { fn_00a935d8(0.0001f); r = stub_00a88558(); } return r;'],'int')
H=E0+'struct Vm { int z0; int m_4; int m_8; char z12[52]; int m_64, m_68; char z72[52]; int m_124; int m_128; int m_132[1]; }; extern Vm g_01534ce0_; extern "C" { void fn_00a935d8(float); void fn_00a92520(); void fn_00a91634(); }\n'+stub('int','stub_00a7d5a4','int, const char*, int, int*, int*')+'extern "C" int fn_00a7d5a4(int, const char*, int, int*, int*);\n'
E('00a897bc','const char* n, int k','PKci',['int a, b; if (!fn_00a7d5a4(g_01534ce0_.m_124, n, k, &a, &b)) { %s return 0; } fn_00a92520(); g_01534ce0_.m_128 |= 1 << a; g_01534ce0_.m_132[a] = b; fn_00a91634(); return 1;'%LOG('sgxps3.c',4625,'unknown output parameter name (%s)\\n','n')],'int')
H=E0+'struct Cx { u32 m_0; int m_4, m_8, m_12; vector float m_16; }; extern "C" void* fn_00aa6780(int, int);\n'+stub('void','stub_00a89d50','void*')
E('00a8a16c','int a, int n','ii',['Cx* c = (Cx*)fn_00aa6780(n + 16, 1); if (!c) { %s stub_00a89d50(0); return 0; } u32 d = (u32)c + 16; *(vector float*)d = (vector float)vec_splat_u32(0); c->m_0 = d; c->m_4 = n; c->m_8 = 0; c->m_12 = a; return c;'%LOG('sgxps3.c',4202,'failed to create command context\\n'),'Cx* c = (Cx*)fn_00aa6780(n + 16, 1); if (c) { u32 d = (u32)c + 16; *(vector float*)d = (vector float)vec_splat_u32(0); c->m_0 = d; c->m_4 = n; c->m_8 = 0; c->m_12 = a; return c; } %s stub_00a89d50(0); return 0;'%LOG('sgxps3.c',4202,'failed to create command context\\n')],'void*')
H=E0+'typedef unsigned long long u64; struct Aq { char z[80]; short* m_80; int m_84; char z88[128]; int z216[16]; int m_280, m_284_, m_288, m_292; }; struct Aq2 { char z[80]; short* m_80; int m_84; char z88[128]; int m_216[16]; int m_280, m_284, m_288, m_292; }; extern Aq2 g_01537780_;\n'
import subprocess
o=subprocess.run(['python3',S+'/hd.py','00a90388'],capture_output=True,text=True).stdout
fm=re.search(r'lwz r6="([^"]*)"',o,re.S).group(1).replace('\n','\\n'); print(repr(fm))
E('00a90388','int x','i',[('if (g_01537780_.m_84 <= g_01537780_.m_288) { %s return; } '%LOG('sgxps3ps3.c',1922,fm,'g_01537780_.m_288','x'))+q for q in ('g_01537780_.m_80[g_01537780_.m_280] = x; g_01537780_.m_280 = (g_01537780_.m_280 + 1) % g_01537780_.m_84; g_01537780_.m_288++; g_01537780_.m_216[g_01537780_.m_292]++;','g_01537780_.m_216[g_01537780_.m_292]++; g_01537780_.m_80[g_01537780_.m_280] = x; g_01537780_.m_288++; g_01537780_.m_280 = (g_01537780_.m_280 + 1) % g_01537780_.m_84;')])
H='typedef long long s64; struct Tq { s64 m_0, m_8; }; struct Tr { char z[512]; struct { s64 z[6]; s64 m_48; s64 q[9]; } m_512[128]; }; struct Tt { char z0[512]; struct { char z[48]; s64 m_48; char y[72]; } m_512[129]; int m_17024; char z17028[2068]; int m_19096; char z19100[1124]; u32 m_20224; int m_20228_; }; struct Tu { u32 z; unsigned short a, b; };\n'
BD='s->m_512[s->m_17024 + 1].m_48 X'
for y in ('*(unsigned short*)((char*)s + 20230)',):
  E('00a90180','Tt* s','P2Tt',['*(s64*)((char*)s + 656 + s->m_17024 * 128 + 48) = 0x30000 | %s; s->m_20224 += (s->m_20228_ + 3) & ~3; if (s->m_17024 > 0 && s->m_512[s->m_17024].m_48 >= 0) { s->m_19096 += 3; s->m_17024++; } else { s->m_19096 += 2; s->m_17024++; }'%y])
H=E0+'extern "C" { void fn_00aa47f0(void*); }\n'+SC+'struct Wm { u32 m_0, m_4; }; struct Wt { unsigned long long m_0; };\nstatic inline void sj(unsigned long long t, u32 v) { register unsigned long long r3 __asm__("3") = t; register u32 r4 __asm__("4") = v; register u32 r11 __asm__("11") = 44; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r11) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); }\n'
E('00a905b8','Wm* p','P2Wm',['if (p) { if (p->m_4) sc1(106, p->m_4); if (p->m_0) sc1(101, p->m_0); fn_00aa47f0(p); }'])
E('00a9064c','Wt* p','P2Wt',['if (p) { if (p->m_0) sj(p->m_0, 0); fn_00aa47f0(p); }'])

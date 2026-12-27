import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/h6.py').read(); exec(t[:t.index("H='''typedef long")])
CL='"r0", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"'
SC='static inline int sc1(int k, u64 a) { register u64 p1 __asm__("3") = a; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : %s); return p1; }\nstatic inline int sc2(int k, u64 a, u64 b) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : %s); return p1; }\n'%(CL,CL)
SCF='#define CLB "r0","r4","r5","r6","r7","r8","r9","r10","r12","lr","ctr","xer","cr0","cr1","cr5","cr6","cr7","memory"\nstatic inline int sc1(int k, u64 a) { register u64 p1 __asm__("3") = a; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : CLB); return p1; }\n'
SCF+=SC.split('\n')[1].replace('"r0", ','"r0", "r5", "r6", "r7", "r8", "r9", "r10", ')+'\n'
K='struct Tm { u32 a; int m_4, m_8, m_12; }; struct Fq { Tm* m_0; u32 m_4, m_8, m_12, m_16; u32 z20; u32 z24; int m_28, m_32; }; extern "C" void fn_00ab5110(void*);\n'
for tag,s in (('A',SC),('B',SCF)):
    H=s+K
    E('00aac898','Fq* p','P2Fq',['if (p) { if (p->m_8) sc1(106, p->m_8); if (p->m_4) sc1(101, p->m_4); p->m_4 = 0; p->m_12 = 0; p->m_0 = 0; p->m_8 = 0; }','if (!p) return; if (p->m_8) sc1(106, p->m_8); if (p->m_4) sc1(101, p->m_4); __builtin_memset(p, 0, 16);'])
    T=['Tm* t = 0; if (p && p->m_32 >= 0) t = &p->m_0[p->m_32]; ']
    E('00aaee4c','Fq* p','P2Fq',[x+b for x in T for b in ['t->m_12++; t->m_4 = (t->m_4 + 1) % p->m_28; sc1(108, p->m_12); sc1(104, p->m_8);','t->m_4 = (t->m_4 + 1) % p->m_28; t->m_12++; sc1(108, p->m_12); sc1(104, p->m_8);']])
    E('00aaf2f4','Fq* p','P2Fq',[x+b for x in T for b in ['t->m_12--; t->m_8 = (t->m_8 + 1) % p->m_28; sc1(108, p->m_16); sc1(104, p->m_8);','t->m_8 = (t->m_8 + 1) % p->m_28; t->m_12--; sc1(108, p->m_16); sc1(104, p->m_8);']])
    E('00aae860','u64 m','y',['sc2(102, m, 0);'])
    E('00aacaf8','Q* p','P1Q',['if (p) { if (p->m_8) sc2(44, p->m_8, 0); fn_00ab5110(p); }']) if 0 else None
    H=s+'struct Q { u32 a[2]; u64 m_8; u32 m_16; }; struct R { u32 a[2]; u32 m_8, m_12, m_16; }; extern "C" void fn_00ab5110(void*);\n'
    E('00aacaf8','Q* p','P1Q',['if (p) { if (p->m_8) sc2(44, p->m_8, 0); fn_00ab5110(p); }'])
    E('00aaca34','R* p','P1R',['if (p) { if (p->m_16) sc1(106, p->m_16); if (p->m_12) sc1(106, p->m_12); if (p->m_8) sc1(101, p->m_8); fn_00ab5110(p); }'])

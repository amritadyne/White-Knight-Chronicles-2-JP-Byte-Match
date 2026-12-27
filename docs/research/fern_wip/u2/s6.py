import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/s1.py').read(); exec(t[:t.index("H='typedef long long s64; typedef")]);
LE='static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }\n'
ND4='struct Nd { Nd* m_0; Nd* m_4; int m_8; int m_12; };\n'
N2='static inline Nd* nx(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) n = 0; return n; }\nstatic inline void ini(Nd* s) { s->m_0 = s; s->m_4 = s; s->m_12 = 0; s->m_8 = -1; }\n'
def LOG(f,l,fmt,*a): return 'if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/%s", %d, "%s"%s);'%(f,l,fmt,''.join(', '+x for x in a))
def LG2(f,l,fmt,*a): return 'if (g_0141b690_[0] & 2) fn_00aa5d44(g_01431570_[0], "d:/prj/sgx/newsgsys/source/sgx/%s", %d, "%s"%s);'%(f,l,fmt,''.join(', '+x for x in a))
BQ='typedef long long s64;\n'+ND4+N2+E0+'struct Sq : Nd { void* m_16; Nd m_20; int m_36, m_40, m_44; }; struct Tk : Nd { char z16[8]; short m_24, m_26, m_28; char z30[34]; int m_64, m_68, m_72, m_76; char z80[5]; u8 m_85; }; struct Gq { int z0; Nd m_4; Nd m_20; Sq* m_36; int m_40; Nd m_44; int z60, z64, m_68; }; %sGq g_01538acc_; extern "C" { void fn_00a7a920(int); void fn_00a844d4(int); void fn_00a94c20(int); }\n'
INI='s->m_12 = 1; s->m_16 = p; ini(&s->m_20); s->m_44 = 0; s->m_36 = 0; s->m_40 = 0;'
def V3(a,sig,m,bodies,rt='void'): go(a,[BQ%x+u+INS+rt+' f(%s) { %s }\n// as ._Z1f%s %s\n'%(sig,b,m,a) for b in bodies for u in (UL2,UL) for x in ('','extern ')])
V3('00a9b758','void* p','Pv',['Sq* s = (Sq*)nx(&g_01538acc_.m_20); if (!s) { %s return -1; } %s unl(s); ins(s, &g_01538acc_.m_4); return s->m_8;'%(LG2('sgxseq.c',268,'empty sequence slot\\n'),INI),'Nd* s0 = g_01538acc_.m_20.m_4; Sq* s; if (s0->m_8 >= 0) s = (Sq*)s0; else s = 0; if (!s) { %s return -1; } %s unl(s); ins(s, &g_01538acc_.m_4); return s->m_8;'%(LG2('sgxseq.c',268,'empty sequence slot\\n'),INI)],'int')
V3('00a97ef0','Tk* t','P2Tk',['if (g_01538acc_.m_68) { t->m_85 = 1; return; } if (t->m_28 >= 0) fn_00a7a920(t->m_28); if (t->m_26 >= 0) fn_00a844d4(t->m_26); if (t->m_24 >= 0) fn_00a94c20(t->m_24); t->m_12 = 0; unl(t); ins(t, &g_01538acc_.m_44);'])
H=BQ%'extern '
E('00a982fc','int id, const char* n','iPKc',['if (id >= 0 && id <= g_01538acc_.m_40 - 1) { Sq* s = &g_01538acc_.m_36[id]; if (s->m_12 & 1) return s; } if (n && (g_0141b690_[0] & 2)) fn_00aa5d44(g_01431570_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxseq.c", 195, "sgxSeq%s unknown ID (%d)\\n", n, id); return 0;'],'Sq*')
H+=stub('void','stub_00a97ef0','Tk*')
E('00a98008','Sq* s, int k','P2Sqi',['Tk* n; for (Tk* t = (Tk*)nx(&s->m_20); t; t = n) { n = (Tk*)nx(t); if (t->m_8 == k) stub_00a97ef0(t); }'])
E('00a98158','Tk* s, int k, int v','P2Tkii',['if (k == -1) { s->m_85 = 1; return 1; } if (k == -2) { s->m_72 = v; s->m_76 = 0; return 1; } if (k < 0 || k > s->m_68 - 1) { %s return 1; } s->m_72 = s->m_64 + k; return 0;'%LOG('sgxseq.c',1156,'out of range jump (%d)\\n','k'),'switch (k) { case -1: s->m_85 = 1; return 1; case -2: s->m_72 = v; s->m_76 = 0; return 1; } if (k >= 0 && k <= s->m_68 - 1) { s->m_72 = s->m_64 + k; return 0; } %s return 1;'%LOG('sgxseq.c',1156,'out of range jump (%d)\\n','k')],'int')
H=''
E('00a97e14','int a, int b','ii',['return a ? a : b;','if (a) return a; return b;'],'int')
H='struct Cm { int m_0, m_4; }; struct Sq { int z[3]; int m_12; };\n'
E('00a97cdc','Sq* s, Cm* q','P2SqP2Cm',['int n = q->m_4 ? s->m_12 | 512 : s->m_12 & ~512; if (s->m_12 != n) s->m_12 = n;'])
H=E0+'struct Rs { char z[12]; int m_12; char y[124]; int m_140, m_144; char* m_148; char m_152[256]; int m_408; char w[12]; }; struct Gr { int a; Rs* m_4; int m_8; }; extern Gr g_01538a80_; extern "C" { void fn_00a8047c(void*, void*, int); void fn_00aa5524(float); }\n'
E('00a93b0c','int id, const char* n','iPKc',['if (id >= 0 && id <= g_01538a80_.m_8 - 1) { Rs* s = &g_01538a80_.m_4[id]; if (s->m_12 & 1) return s; } if (n && (g_0141b690_[0] & 2)) fn_00aa5d44(g_01431570_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxres.c", 166, "sgxRes%s unknown ID (%d)\\n", n, id); return 0;'],'Rs*')
H+=stub('Rs*','stub_00a93b0c','int, const char*')+SC+'static inline void us(unsigned long long a) { register unsigned long long r3 __asm__("3") = a; register u32 r11 __asm__("11") = 141; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); }\n'
E('00a967a8','int id, void* p, int n','iPvi',['Rs* s = stub_00a93b0c(id, "AttachBodyFile"); if (s) { s->m_140 = 2; s->m_144 = n; fn_00a8047c(p, s->m_152, 256); s->m_148 = s->m_152; return 1; } return 0;','Rs* s = stub_00a93b0c(id, "AttachBodyFile"); if (!s) return 0; s->m_140 = 2; s->m_144 = n; fn_00a8047c(p, s->m_152, 256); s->m_148 = s->m_152; return 1;'],'int')
E('00a96098','int id, int w','ii',['Rs* s = stub_00a93b0c(id, "SyncUse"); int r = 0; if (s) { r = s->m_408 > 0; if (w) while (r) { fn_00aa5524(0.0f); us(100); r = s->m_408 > 0; } } return r;','Rs* s = stub_00a93b0c(id, "SyncUse"); if (!s) return 0; int r = s->m_408 > 0; if (w) { while (r) { fn_00aa5524(0.0f); us(100); r = s->m_408 > 0; } } return r;'],'int')
H='typedef long long s64;\n'+LE+'struct Wv { char z[12]; u32 m_12; };\n'+stub('Wv*','stub_00a95398','int, int, int*')+stub('int','stub_00a959b4','Wv*, s64, int')
E('00a95cb8','int a, int b, double d, int g, int h','iidii',['Wv* w = stub_00a95398(a, b, 0); s64 r = -1; if (w) { r = (s64)(X * d); if (g) r = stub_00a959b4(w, r, h); } return r;'.replace('X',x) for x in ('(int)le(w->m_12)','(double)(int)le(w->m_12)')],'s64')
E('00a95cb8','int a, int b, float d, int g, int h','iifii',['Wv* w = stub_00a95398(a, b, 0); s64 r = -1; if (w) { r = (s64)((double)(int)le(w->m_12) * d); if (g) r = stub_00a959b4(w, r, h); } return r;'],'s64')
E('00a95be4','int a, int b, s64 x, int g, int h','iixii',['Wv* w = stub_00a95398(a, b, 0); if (w) { int n = le(w->m_12); if (g) x = stub_00a959b4(w, x, h); return (double)x / n; } return -1.0;','Wv* w = stub_00a95398(a, b, 0); if (!w) return -1.0; if (g) x = stub_00a959b4(w, x, h); return (double)x / (int)le(w->m_12);'],'double')

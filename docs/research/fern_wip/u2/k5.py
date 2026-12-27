import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/h6.py').read(); exec(t[:t.index("H='''typedef long")])
H='struct Cc { u32 v; char z[216]; u32 m_220; }; struct Rg { char z[48]; long long m_48; long long q; long long m_64; };\n#define UL(x) __builtin_expect(!!(x), 0)\n#define LK(x) __builtin_expect(!!(x), 1)\n'
e='(int)((r->m_64 + r->m_48 - 1) / c->m_220 - r->m_48 / c->m_220 + 1)'
E('00ab70b8','Cc* c, Rg* r','P2CcP2Rg',[a%b for a in ['if (UL(r->m_64 <= 0)) return 0; if (UL(r->m_64 >= (long long)c->m_220 * 0x7ffffffe)) return 0x7fffffff; return %s;','if (r->m_64 <= 0) return 0; if (UL(r->m_64 >= (long long)c->m_220 * 0x7ffffffe)) return 0x7fffffff; return %s;'] for b in [e]],'int')
H='struct Rq { char z[20]; u32 m_20, m_24; }; struct Rm { char z[220]; u32 m_220; char y[48]; char* m_272; }; struct Ap { u32 a[4]; void (*m_16)(void*, void*, u32); }; extern Ap g_0141c5d8_; extern "C" void fn_00bc8580(void*, const void*, u32);\n#define LK(x) __builtin_expect(!!(x), 1)\nstatic inline void cp(void* d, const void* s, u32 n) { if (LK(n >= 4096)) g_0141c5d8_.m_16(d, (void*)s, n); else fn_00bc8580(d, s, n); }\n'
E('00ab776c','Rm* c, Pr h, int i, void* s, Rq* r'.replace('Pr','int'),'P2RmiiPvP2Rq',['char* d = c->m_272 + i * c->m_220; if (LK(r->m_20 >= 4096)) g_0141c5d8_.m_16(d, s, r->m_20); else fn_00bc8580(d, s, r->m_20); r->m_24 = r->m_20; return true;','cp(c->m_272 + i * c->m_220, s, r->m_20); r->m_24 = r->m_20; return true;'],'bool')
H=H.replace('struct Rm','struct Hd { u32 h; ~Hd(); }; struct H4 { u32 h; H4(const H4&); }; struct Rm')

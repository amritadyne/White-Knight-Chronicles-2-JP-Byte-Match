import os,re,itertools
t=open(os.environ['S']+'/u2/g7.py').read()
b4=open(os.environ['S']+'/u2/g4.py').read()
exec(b4[:b4.index("H='''struct Pt")])
exec(t[t.index("H='''struct Io"):t.index("O=[]\nfor x in")])
O=[]
for x in ['p->m_12 == 0 ? 0 : p->m_12 == 1 ? 21 : 21','p->m_12 ? (p->m_12 ? 21 : 0) : 0','cv(p->m_12)','cw(p->m_12)','cx(p->m_12)','cy(p->m_12)','cz(p->m_12)']:
    h=H+'''static inline int cv(u32 k) { switch (k) { case 0: return 0; case 1: return 21; case 2: return 21; } return 0; }
static inline int cw(u32 k) { int r = 0; if (k != 0) r = 21; return r; }
static inline int cx(int k) { if (k == 0) return 0; return 21; }
static inline int cy(int k) { int r = k ? 21 : 0; if (k == 0) r = 0; return r; }
static inline int cz(int k) { int r = 21; if (!k) r = 0; return k ? r : 0; }
'''
    O.append(h+'u32 f(P* p) { const void* d = p->m_56; u32 k = p->m_60; if (p->m_12 > 2) return 2; u32 n = k + 72; char* b = (char*)__builtin_alloca(n); char* q = b; fn_00a402a4(q, p->m_28); q += 4; fn_00a402a4(q, fn_00a2e494()); q += 4; if (fn_00a4d86c(p->m_0) == 0) fn_00bc80a0(q, 0, 64); else if (g_01534420_ == 0 || g_01534420_->m_72(p->m_0 & 0x3fffffff, 0xffff, 0, q) != 0) return 52016; if (d && k) fn_00bc8580(q + 64, d, k); return fn_00a4ef04(p->m_120, '+x+', 0xffff, b, n, 192); }\n// as ._Z1fP1P 00a4f8d4\n')
go('00a4f8d4',O)

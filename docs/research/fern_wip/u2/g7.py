import os,re,itertools
t=open(os.environ['S']+'/u2/g6.py').read()
b5=open(os.environ['S']+'/u2/g5.py').read(); b4=open(os.environ['S']+'/u2/g4.py').read()
exec(b4[:b4.index("H='''struct Pt")])
exec(b5[b5.index("H='''struct Ds"):b5.index("O=[]\nfor dc in")])
exec(t[t.index("O=[]\nfor q in itertools"):t.index("k=t.index(")])
exec(b5[b5.index("H='''typedef void (*Cb)(void*"):b5.index("O=[]\nfor sz in")])
exec(t[t.index("O=[]\nfor d0,s1"):])
H='''struct Io { u32 z[18]; int (*m_72)(u32, u16, int, void*); }; extern Io* g_01534420_; struct P { u32 m_0; u32 z[2]; u32 m_12; u32 y[3]; u32 m_28; u32 x[6]; const void* m_56; u32 m_60; u32 w[14]; void* m_120; };
extern "C" { void fn_00a402a4(void*, u32); u32 fn_00a2e494(); int fn_00a4d86c(u32); u32 fn_00a4ef04(void*, int, u16, void*, u32, int); void* fn_00bc80a0(void*, int, u32); void* fn_00bc8580(void*, const void*, u32); }
'''
O=[]
for x in ['p->m_12 ? 21 : 0','(p->m_12 != 0 ? 21 : 0) & 21','(p->m_12 == 0 ? 0 : p->m_12 == 0 ? 0 : 21)','(-(p->m_12 != 0)) & 21 & 21']:
  for c in ['if (fn_00a4d86c(p->m_0) == 0) fn_00bc80a0(q, 0, 64); else if (g_01534420_ == 0 || g_01534420_->m_72(p->m_0 & 0x3fffffff, 0xffff, 0, q) != 0) return 52016; ','if (fn_00a4d86c(p->m_0)) { if (g_01534420_ == 0) return 52016; if (g_01534420_->m_72(p->m_0 & 0x3fffffff, 0xffff, 0, q)) return 52016; } else fn_00bc80a0(q, 0, 64); ']:
    for m in ['k','p->m_60']:
      O.append('if (p->m_12 > 2) return 2; const void* d = p->m_56; u32 k = p->m_60; u32 n = k + 72; char* b = (char*)__builtin_alloca(n); char* q = b; fn_00a402a4(q, p->m_28); q += 4; fn_00a402a4(q, fn_00a2e494()); q += 4; '+c+'if (d && MM) fn_00bc8580(q + 64, d, MM); return fn_00a4ef04(p->m_120, '.replace('MM',m)+x+', 0xffff, b, n, 192);')
      O[-1]=O[-1].replace('if (p->m_12 > 2) return 2; const void* d = p->m_56; u32 k = p->m_60;','const void* d = p->m_56; u32 k = p->m_60; if (p->m_12 > 2) return 2;')
E('00a4f8d4','P* p','P1P',O,'u32')

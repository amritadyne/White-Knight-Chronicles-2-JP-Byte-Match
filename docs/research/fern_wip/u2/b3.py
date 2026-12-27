import os,bat,itertools,re
exec(open(os.environ['S']+'/u2/b1.py').read().split("W='if (n &&")[0])
B='fn_00a92520(); p->m_22++; fn_00a91634(); p->m_72(p->m_80, p->m_76); fn_00a92520(); p->m_22--; fn_00a91634();'
G('00a7a138',D,'void f(Bm* p)','_Z1fP2Bm',['if (p->m_22 > 0) return; if (p->m_72 == 0) return; int k = p->m_64; if (p->m_84 < k) return; '+B,'if (p->m_22 > 0) return; if (p->m_72 == 0) return; const int k = p->m_64; const int l = p->m_84; if (l < k) return; '+B,'if (p->m_22 > 0) return; if (p->m_72 == 0) return; if (p->m_64 - p->m_84 > 0) return; '+B])
D+='''#define MN(a,b) ((a)<(b)?(a):(b))
#define MX(a,b) ((a)>(b)?(a):(b))
static inline void set(Bm* p, void (*cb)(int, int), int a, int n, int b) { fn_00a92520(); p->m_84 = n; p->m_72 = cb; p->m_80 = a; p->m_76 = b; fn_00a91634(); }
'''
O=[]
for m in ['MX(MN(p->m_44, n), 0)','MX(0, MN(p->m_44, n))','MX(MN(n, p->m_44), 0)']:
  O.append('Bm* p = stub_00a799c0(id, "SetLowBufCallback"); if (p) { set(p, cb, a, '+m+', b); stub_00a7a138(p); }')
  O.append('Bm* p = stub_00a799c0(id, "SetLowBufCallback"); if (p) { n = MN(n, p->m_44); set(p, cb, a, MX(n, 0), b); stub_00a7a138(p); }')
  O.append('Bm* p = stub_00a799c0(id, "SetLowBufCallback"); if (p) { struct { int n; } s; s.n = '+m+'; fn_00a92520(); p->m_84 = s.n; p->m_72 = cb; p->m_80 = a; p->m_76 = b; fn_00a91634(); stub_00a7a138(p); }')
  O.append('Bm* p = stub_00a799c0(id, "SetLowBufCallback"); if (p) { int m = p->m_44; if (m > n) m = n; if (m < 0) { m = 0; } fn_00a92520(); p->m_84 = m; p->m_72 = cb; p->m_80 = a; p->m_76 = b; fn_00a91634(); stub_00a7a138(p); }')
  O.append('Bm* p = stub_00a799c0(id, "SetLowBufCallback"); if (p) { u32 m = '+m+'; fn_00a92520(); p->m_84 = m; p->m_72 = cb; p->m_80 = a; p->m_76 = b; fn_00a91634(); stub_00a7a138(p); }')
G('00a7a204',D,'void f(int id, void (*cb)(int, int), int a, int n, int b)','_Z1fiPFviiEiii',O)
G('00a7a204',D,'void f(int id, u32 cb, u32 a, int n, u32 b)','_Z1fijjij',[o.replace('m_72 = cb','m_72 = (void (*)(int, int))cb') for o in O if 'set(' not in o])

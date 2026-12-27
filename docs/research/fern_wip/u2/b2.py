import os,bat,itertools,re
exec(open(os.environ['S']+'/u2/b1.py').read().split("W='if (n &&")[0])
O=[]
for a,b,c,e in itertools.product(['int o = 0; Bm* p = stub_00a799c0(id, "AlignBuf");','Bm* p = stub_00a799c0(id, "AlignBuf"); int o = 0;'],['int s0 = s; s = (a + s - 1) / a * a; o = s - s0;','const int t = (s + a - 1) / a * a; o = t - s; s = t;','int q = s; s = a * ((a + q - 1) / a); o = s - q;','o = s; s = (a + s - 1) / a * a; o = s - o;'],['n = n / b * b;','n = b * (n / b);'],['p->m_40 = s; p->m_44 = n; p->m_48 = a; p->m_52 = b;']):
    O.append(a+' if (p) { int s = p->m_28; if (a > 0) { '+b+' } int n = p->m_32 - o; if (b > 0) '+c+' '+e+' }')
G('00a79f8c',D,'void f(int id, int a, int b)','_Z1fiii',O)
B='fn_00a92520(); p->m_22++; fn_00a91634(); p->m_72(p->m_80, p->m_76); fn_00a92520(); p->m_22--; fn_00a91634();'
G('00a7a138',D,'void f(Bm* p)','_Z1fP2Bm',['if (p->m_22 > 0) return; if (p->m_72 == 0) return; if (p->m_64 > p->m_84) return; '+B,'if (p->m_22 > 0 || p->m_72 == 0 || p->m_64 > p->m_84) return; '+B])
O=[]
D+='''static inline int mn(int a, int b) { return a < b ? a : b; }
static inline int mx(int a, int b) { return a > b ? a : b; }
#define MN(a,b) ((a)<(b)?(a):(b))
#define MX(a,b) ((a)>(b)?(a):(b))
'''
for m,st,sig in itertools.product(['n = mx(mn(p->m_44, n), 0);','n = MX(MN(p->m_44, n), 0);','n = MX(MN(n, p->m_44), 0);','n = mx(mn(n, p->m_44), 0);','n = p->m_44 > n ? n : p->m_44; if (n < 0) n = 0;','int m = p->m_44; if (m > n) m = n; if (m < 0) m = 0; n = m;'],['p->m_84 = n; p->m_72 = cb; p->m_80 = a; p->m_76 = b;','p->m_72 = cb; p->m_80 = a; p->m_76 = b; p->m_84 = n;','p->m_72 = cb; p->m_80 = a; p->m_84 = n; p->m_76 = b;'],[0]):
    O.append('Bm* p = stub_00a799c0(id, "SetLowBufCallback"); if (p) { '+m+' fn_00a92520(); '+st+' fn_00a91634(); stub_00a7a138(p); }')
G('00a7a204',D,'void f(int id, void (*cb)(int, int), int a, int n, int b)','_Z1fiPFviiEiii',O)
D='struct Nd { u32 z[2]; Nd* m_8; u32 y[2]; void* m_20; };\nstruct Sm { Nd* p; };\n'
B=['void* r = 0; while (p) { r = p->m_20; if (r) break; p = p->m_8; } return r;']
for sg,m,pre in (('u64 q','y','Nd* p = (Nd*)q;'),('s64 q','x','Nd* p = (Nd*)q;'),('void* q','Pv','Nd* p = (Nd*)q;'),('Nd& q','R2Nd','Nd* p = &q;')):
    G('00a7b1a8',D,'void* f(%s)'%sg,'_Z1f'+m,[pre+b for b in B]+[pre+'void* r = 0; if (q%s) { do { r = p->m_20; if (r) break; p = p->m_8; } while (p); } return r;'%(' != 0' if '&' not in sg else '.m_8 || 1')])
O=[]
D='struct Bu { u16 z0[2]; u16 m_4, z6; Bu* m_8; Bu* m_12; Bu* m_16; };\n'
for a,st,b in itertools.product(['Bu** q = &p->m_16; while (*q) q = &(*q)->m_12;','Bu** q; for (q = &p->m_16; *q; q = &(*q)->m_12) ;'],list(itertools.permutations(['c->m_12 = 0; ','*q = c; ','c->m_8 = p; '])),['Bu* k = p; do { k->m_4 += c->m_4; k = k->m_8; } while (k);','do { p->m_4 += c->m_4; p = p->m_8; } while (p);']):
    O.append('if (p && c) { '+a+' '+''.join(st)+b+' }')
G('00a7b654',D,'void f(Bu* p, Bu* c)','_Z1fP2BuS0_',O)

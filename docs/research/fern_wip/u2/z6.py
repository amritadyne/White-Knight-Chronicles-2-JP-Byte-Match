exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
import itertools
t=DL+'typedef long long s64; struct Th { s64 m_0; u32 a, b; }; extern "C" { int fn_00aa6780(int, int); int fn_0105af68(s64*, void (*)(), int, int, u32, int, const char*); void fn_00a90f70(); }\n'+stub('void','stub_00a9064c','Th*')
O=[]
for n1 in ('n1','nm'):
 e1=EE('sgxps3ps3.c',217,"can't allocate thread buffer (%s)\\n",n1); e2=EE('sgxps3ps3.c',226,'failed to create thread (%s)\\n','nm')
 B='if (sz <= 0) sz = 16384; int q = fn_00aa6780(16, 1); Th* h = (Th*)q; if (q == 0) { %s } else { h->a = fn; h->b = arg; if (fn_0105af68(&h->m_0, fn_00a90f70, q, pr, sz, 1, nm) == 0) return h; %s } stub_00a9064c(h); return 0;'%(e1,e2)
 O.append((t,'const char* n1 = (const char*)n_; const char* nm = n1; '+B))
 O.append((t,'const char* n1 = (const char*)n_; const char* nm = (const char*)(u32)n_; '+B))
 O.append((t,'const char* nm = (const char*)(u32)n_; const char* n1 = nm; '+B))
 O.append((t+'static inline void er(int n_) { const char* n1 = (const char*)n_; %s }\n'%e1.replace(', nm',', n1'),'const char* nm = (const char*)n_; '+B.replace(e1,'er(n_);')))
G('00a90e24','int n_, u32 fn, u32 arg, int pr, int sz','ijjii',O,"Th*",w=1500)
O2=[(h,b.replace('int q = ','').replace('Th* h = (Th*)q; if (q == 0)','Th* h; if ((h = (Th*)q) == 0)') if 0 else b.replace('sz <= 0','!(sz > 0)')) for h,b in O]
O2+=[(h,b.replace('if (sz <= 0) sz = 16384;','int sk = sz > 0 ? sz : 16384;').replace('pr, sz','pr, sk')) for h,b in O]
G('00a90e24','u32 n_, u32 fn, u32 arg, int pr, int sz','jjjii',O2,"Th*",w=1500)

exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
t=DL+'typedef long long s64; struct Th { s64 m_0; u32 a, b; }; extern "C" { %s fn_00aa6780(int, int); int fn_0105af68(s64*, void (*)(), int, int, u32, int, const char*); void fn_00a90f70(); }\n'+stub('void','stub_00a9064c','Th*')
e1=EE('sgxps3ps3.c',217,"can't allocate thread buffer (%s)\\n",'nm'); e2=EE('sgxps3ps3.c',226,'failed to create thread (%s)\\n','nm')
O=[]
for z in ('if (sz <= 0) sz = 16384;','if (sz < 1) sz = 16384;','sz = sz > 0 ? sz : 16384;','int k = sz; if (k <= 0) k = 16384;'):
 v='k' if 'int k' in z else 'sz'
 for a in ('Th* h = (Th*)fn_00aa6780(16, 1);',):
  for c in ('%s (!h) { E1 stub_00a9064c(h); return 0; } h->a = fn; h->b = arg; if (fn_0105af68(&h->m_0, fn_00a90f70, (int)h, pr, SZ, 1, nm) != 0) { E2 stub_00a9064c(h); return 0; } return h;'%'if',
   'if (h) { h->a = fn; h->b = arg; if (fn_0105af68(&h->m_0, fn_00a90f70, (int)h, pr, SZ, 1, nm) != 0) { E2 stub_00a9064c(h); h = 0; } } else { E1 stub_00a9064c(h); h = 0; } return h;',
   'if (h) { h->a = fn; h->b = arg; int r = fn_0105af68(&h->m_0, fn_00a90f70, (int)h, pr, SZ, 1, nm); if (r == 0) return h; E2 } else { E1 } stub_00a9064c(h); return 0;',
   'if (h) { h->a = fn; h->b = arg; if (!fn_0105af68(&h->m_0, fn_00a90f70, (int)h, pr, SZ, 1, nm)) goto o; E2 } else { E1 } stub_00a9064c(h); h = 0; o: return h;',
   'bool ok = false; if (h) { h->a = fn; h->b = arg; if (!fn_0105af68(&h->m_0, fn_00a90f70, (int)h, pr, SZ, 1, nm)) ok = true; else { E2 } } else { E1 } if (!ok) { stub_00a9064c(h); h = 0; } return h;'):
   for r in ('int','Th*'):
    O.append((t%r,z+' '+a+' '+c.replace('E1',e1).replace('E2',e2).replace('SZ',v)))
G('00a90e24','const char* nm, u32 fn, u32 arg, int pr, int sz','PKcjjii',O,'Th*',w=1500)
sc,D=bat.score('00a90e24',['#include "wkc2.h"\n'+h+'Th* f(const char* nm, u32 fn, u32 arg, int pr, int sz) { %s }\n// as ._Z1fPKcjjii 00a90e24\n'%b for h,b in O]); print(sc)

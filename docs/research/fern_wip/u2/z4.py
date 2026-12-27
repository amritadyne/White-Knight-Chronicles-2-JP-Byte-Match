exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
H0='typedef long long s64; struct Mt { int m_0, z; char m_8[24]; }; struct Gs { char z[304]; Mt m_304; };\nextern "C" void fn_0105b1c8(void*);\n'
O=[]
for g in ('Gs g_01537780_;\n','extern "C" { extern Gs g_01537780_; }\n'):
  for x in ('__builtin_memset(m, 0, 32);','s64* p = (s64*)m; p[3] = 0; p[0] = 0; p[1] = 0; p[2] = 0;','s64* p = (s64*)m; p[0] = 0; p[1] = 0; p[2] = 0; p[3] = 0;','*m = z0;'):
   for pr in ('Mt* m','Mt& mm'):
    fx='static inline void fi(%s) { %sif (m->m_0) { fn_0105b1c8(m->m_8); %s } }\n'%(pr,'Mt* m = &mm; ' if 'mm' in pr else '',x)
    O.append((H0+'static const Mt z0 = {0};\n'+fx+g,'fi(%sg_01537780_.m_304);'%('&' if 'mm' not in pr else '')))
    O.append((H0+'static const Mt z0 = {0};\n'+g,'Mt* m = &g_01537780_.m_304; if (g_01537780_.m_304.m_0) { fn_0105b1c8(g_01537780_.m_304.m_8); %s }'%x))
G('00a92888','','v',O,w=600)
t=DL+'typedef long long s64; struct Th { s64 m_0; u32 a, b; }; extern "C" { int fn_00aa6780(int, int); int fn_0105af68(s64*, void (*)(), int, int, u32, int, const char*); void fn_00a90f70(); }\n'+stub('void','stub_00a9064c','Th*')
O=[]
for c1 in ('nm','(const char*)(u32)nm'):
 e1=EE('sgxps3ps3.c',217,"can't allocate thread buffer (%s)\\n",c1); e2=EE('sgxps3ps3.c',226,'failed to create thread (%s)\\n','nm')
 for sg in (0,1):
  for se in ('h->a = fn; h->b = arg;','h->b = arg; h->a = fn;'):
   O.append((t,'if (sz <= 0) sz = 16384; int q = fn_00aa6780(16, 1); Th* h = (Th*)q; if (!q) { %s goto x; } %s if (fn_0105af68(&h->m_0, fn_00a90f70, q, pr, sz, 1, nm) != 0) { %s goto x; } return h; x: stub_00a9064c(h); return 0;'%(e1,se,e2)))
   O.append((t,'if (sz <= 0) sz = 16384; int q = fn_00aa6780(16, 1); Th* h = (Th*)q; if (q == 0) { %s } else { %s if (fn_0105af68(&h->m_0, fn_00a90f70, q, pr, sz, 1, nm) == 0) return h; %s } stub_00a9064c(h); return 0;'%(e1,se,e2)))
G('00a90e24','const char* nm, u32 fn, u32 arg, int pr, int sz','PKcjjii',O,'Th*')
O=[(h,'const char* nm = (const char*)n_; '+b) for h,b in O]
G('00a90e24','int n_, u32 fn, u32 arg, int pr, int sz','ijjii',O,'Th*')

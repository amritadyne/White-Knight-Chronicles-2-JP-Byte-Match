exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
H='#include <stdarg.h>\nextern "C" { void fn_01056944(char*, const char*, va_list); int fn_00a95f74(const char*); }\n'
G('00a965e8','const char* s, ...','PKcz',['char b[256]; va_list v; va_start(v, s); fn_01056944(b, s, v); return fn_00a95f74(b);','va_list v; char b[256]; va_start(v, s); fn_01056944(b, s, v); return fn_00a95f74(b);','char b[256]; va_list v; va_start(v, s); fn_01056944(b, s, v); va_end(v); int r = fn_00a95f74(b); return r;'],'int')
ST='struct Ps { char z[4608]; int q; int z1; u64 p; int m_4624; }; extern "C" { extern Ps g_01537780_; void fn_01059288(int, int); }\ntypedef unsigned long long u64_;\n'.replace('u64 p','unsigned long long p')
O=[]
B='if (g_01537780_.m_4624 && g_01537780_.q) fn_01059288(q, 1); if (g_01537780_.p) { sy4(138, g_01537780_.m_4624, 0, 0, 0); X sy2(44, g_01537780_.p, Y); g_01537780_.p = 0; } if (g_01537780_.m_4624) { sy1(137, g_01537780_.m_4624); sy1(135, g_01537780_.m_4624); g_01537780_.m_4624 = 0; } if (g_01537780_.q) { sy2(129, g_01537780_.q, 0); g_01537780_.q = 0; }'
print(SY[:900])
for h in (ST,ST.replace('extern Ps g_01537780_;','')+'Ps g_01537780_;\n'):
 for x,y in (('unsigned long long s;','(s64)&s'),('unsigned long long s;','(u32)&s')):
  O.append((SY+h,B.replace('X',x).replace('Y',y)))
G('00a9259c','int q','i',O,w=700)
BS='static inline int bs(int r) { return ((r >> 24) & 0xff) | ((r >> 8) & 0xff00) | ((r << 8) & 0xff0000) | (r << 24); }\nstatic inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }\n'
O=[]
for f in ('bs','le'):
 for t in ('(const char*)p + o','(const char*)(o + (u32)p)'):
  for b in ('int e = %s(p[2]); for (int o = 16; o < e; ) { const int* c = (const int*)(T); o += 8; if (%s(c[0]) == id) { if (n) *n = %s(c[1]); return (const char*)p + o; } o += %s(c[1]); } if (n) *n = 0; return 0;','int e = %s(p[2]); int o = 16; while (o < e) { const int* c = (const int*)(T); o += 8; if (%s(c[0]) != id) { o += %s(c[1]); continue; } if (n) *n = %s(c[1]); return (const char*)p + o; } if (n) *n = 0; return 0;'):
   O.append((BS,(b%(f,f,f,f)).replace('T',t)))
G('00a93654','const int* p, int id, int* n','PKiiPi',O,'const char*',w=700)
LS='struct Ls { Ls *n, *p; }; struct Hd { Ls l; int m_8; int m_12; };\n'
O=[]
t=LS+'struct Sg { int m_0; char* m_4; int m_8; Hd m_12; Hd m_28; int z[8]; }; extern "C" { extern Sg g_01538a80_; void fn_00bc80a0(void*, int, u32); void fn_00aa5bb0(u32, const char*, int*, int); int fn_00aa6780(int, int); void fn_00aa4abc(Hd*, char*, int, int); }\nstatic inline void in(Hd* h) { h->l.n = &h->l; h->l.p = &h->l; h->m_8 = -1; h->m_12 = 0; }\nstatic inline void i2(Hd* h) { h->l.p = &h->l; h->l.n = &h->l; h->m_8 = -1; h->m_12 = 0; }\n'
for h in (t,t.replace('extern Sg g_01538a80_;','')+'Sg g_01538a80_;\n'):
 for a in ('in','i2'):
  for b in ('in','i2'):
   for o in ('%s(&g_01538a80_.m_12); %s(&g_01538a80_.m_28);'%(a,b),'%s(&g_01538a80_.m_28); %s(&g_01538a80_.m_12);'%(a,b)):
    O.append((h,'fn_00bc80a0(&g_01538a80_, 0, 76); fn_00aa5bb0(cfg, "sgx-res-nslot", &g_01538a80_.m_8, 64); g_01538a80_.m_4 = (char*)fn_00aa6780(g_01538a80_.m_8 * 424, 1); if (!g_01538a80_.m_4) return 0; %s fn_00aa4abc(&g_01538a80_.m_28, g_01538a80_.m_4, g_01538a80_.m_8, 424); g_01538a80_.m_0 = 1; return 1;'%o))
G('00a97090','u32 cfg','j',O,'int',w=700)

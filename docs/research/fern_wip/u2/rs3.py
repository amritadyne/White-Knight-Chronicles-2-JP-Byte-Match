from rr3 import *
z=open([p for p in __import__('glob').glob(S+'/*/hj_00a41ac4.cpp')][0]).read()
i=z.index('u32 f('); H=z[:i]; j=z.index('\n// as'); body=z[i:j]
V=[]
for R in ('int','u32','u64','long'):
 for O in ('int','u32','u64'):
  for lk in (0,1):
   for or_ in (0,1,2):
    b=body.replace('u32 f(',R+' g(')
    if lk: b=b.replace('if (!g_015346b8_.m_12)','if (__builtin_expect(!g_015346b8_.m_12, 0))').replace('if (!g_015346b8_.m_16)','if (__builtin_expect(!g_015346b8_.m_16, 0))')
    if or_==1: b=b.replace('if (g_015346b8_.m_8 != 1) return 5; if (!g_015346b8_.m_12) return 5; if (!g_015346b8_.m_16) return 5;','if (g_015346b8_.m_8 != 1 || !g_015346b8_.m_12 || !g_015346b8_.m_16) return 5;')
    if or_==2: b=b.replace('if (g_015346b8_.m_8 != 1)','bool ok = false; if (g_015346b8_.m_8 == 1 && g_015346b8_.m_12 && g_015346b8_.m_16) ok = true; if (!ok) return 5; if (0)').replace('if (!g_015346b8_.m_12) return 5; if (!g_015346b8_.m_16) return 5;','')
    V.append(H+'static inline '+b+'\n'+O+' f(u32 i, u32 k, u32 a, u32 b, u32 c, u32 d) { return g(i, k, a, b, c, d) & 1007; }\n// as ._Z1fjjjjjj 00a41ac4\n')
    V.append(H+'static inline '+b+'\n'+O+' f(u32 i, u32 k, u32 a, u32 b, u32 c, u32 d) { '+R+' r = g(i, k, a, b, c, d); return r & 1007; }\n// as ._Z1fjjjjjj 00a41ac4\n')
go2('00a41ac4',V,['-O2'],'u2',900)

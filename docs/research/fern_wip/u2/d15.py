exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
H0=DL+'struct V9 { void *m_0, *m_4, *m_8, *m_12, *m_16, *m_20, *m_24, *m_28, *m_32, *m_36; }; struct Ge { char z[100]; V9 m_100; }; extern "C" { extern Ge g_01534b84_; } extern "C" void* memcpy(void*, const void*, unsigned long); extern "C" void* memset(void*, int, unsigned long);\n'
from collections import defaultdict
e=EE('sgxfilestr.c',728,'invalid replace file stream functions\\n')
CK='p->m_4 && p->m_20 && p->m_28 && p->m_32 && p->m_36'
for ty,m in (('const V9* p','PK2V9'),('u64 p_','y'),('s64 p_','x'),('u32 p_','j')):
 O=[]
 cs=['p'] if 'p_' not in ty else ['p_','p']
 for c in cs:
  for cp in ('g_01534b84_.m_100 = *p;','memcpy(&g_01534b84_.m_100, p, 40);','__builtin_memcpy(&g_01534b84_.m_100, p, sizeof(V9));'):
   for ze in ('memset(&g_01534b84_.m_100, 0, 40);','V9 z = {0}; g_01534b84_.m_100 = z;','__builtin_memset(&g_01534b84_.m_100, 0, sizeof(V9));','V9* q = &g_01534b84_.m_100; q->m_0 = q->m_4 = q->m_8 = q->m_12 = q->m_16 = q->m_20 = q->m_24 = q->m_28 = q->m_32 = q->m_36 = 0;','V9* q = &g_01534b84_.m_100; void** w = (void**)q; for (int i = 0; i < 10; i++) w[i] = 0;'):
    for f_ in ('if (C) { if (K) { P } else { E } } else { Z }','if (!C) { Z } else if (K) { P } else { E }','if (!C) { Z return; } if (K) { P return; } E','if (C) { if (K) { P return; } E return; } Z'):
     pre='' if 'p_' not in ty else ('const V9* p = (const V9*)p_; ' if m!='j' else 'const V9* p = (const V9*)p_; ')
     O.append((H0,pre+f_.replace('C',c).replace('K',CK).replace('P',cp).replace('E',e).replace('Z',ze)))
 G('00a8010c',ty,m,O,w=700)

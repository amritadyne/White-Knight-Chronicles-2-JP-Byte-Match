exec(open(__import__('os').environ['S']+'/u2/f2.py').read())
def mk1(off,n1,n2,n3):
 h='struct Ad { int m_0; union { int m_4; u8 b[4]; }; int y[3]; int m_20; int m_24; }; struct Ob { char z[21]; char m_21[%d]; char m_44[32]; int m_76; char w[64]; Ad m_144; }; struct Qq { char z[100]; union { int m_100; u8 c[4]; }; }; struct Vt { int z[11]; RT (*m_44)(void*, int, int, int, Ob*, Ob*, int, char*, T9); }; extern "C" { extern const Vt g_0135441c_; }\n'%(off-21)
 h+=stub('LT','stub_00a43938','char*, int')+stub('Qq*','stub_00a59cc8','void*')+stub('void','stub_00a38034','Ad*, int')
 O=[]
 for rt in ('int','void*'):
  for lt in ('u32','void*'):
   for t9 in ('u64','u32'):
    for ck in ('if (stub_00a43938(o->m_44, 32) == 32) return -21; if (o->m_144.m_0 != 0) { if (o->m_144.m_0 == 9) { if (o->m_144.m_4 == 0) return -21; } else if (o->m_144.m_20 == 0) return -21; }','if (stub_00a43938(o->m_44, 32) == 32 || !ck(&o->m_144)) return -21;'):
     for fi in ('Ad* d = &o->m_144; if (q->m_100) { d->m_0 = 9; d->m_24 = 0; __builtin_memcpy(d->b, q->c, 4); } else stub_00a38034(d, 0);','cp(&o->m_144, q);'):
      hx=h.replace('RT',rt).replace('T9',t9).replace('LT',lt.replace('void*','int'))+'static inline int ck(const Ad* a) { if (a->m_0 == 0) return 1; if (a->m_0 == 9) return a->m_4 != 0; return a->m_20 != 0; }\nstatic inline void cp(Ad* d, Qq* q) { if (q->m_100) { d->m_0 = 9; d->m_24 = 0; for (int i = 0; i < 4; i++) d->b[i] = q->c[i]; } else stub_00a38034(d, 0); }\n'
      O.append((hx,ck+' if (o->m_76 == 2) { Qq* q = stub_00a59cc8(x); if (!q) return -27; %s } return g_0135441c_.m_44(x, %d, %d, %d, o, o, 0, o->m_21, k);'%(fi,n1,n2,n3)))
 return O
O=[x for x in mk1(44,4,103,192)]
O=[(a.replace('int, char*, u64','int, char*, u64').replace('void* (*m_44)','int (*m_44)'),b.replace(', k)',', (u32)k)')) for a,b in O]
A('00a58134','Ob* o, void* k, void* x','P2ObPvS1_',O,'int',1500)
O=[(a.replace('int, char*, u64','int, char*, u64').replace('void* (*m_44)','int (*m_44)'),b.replace(', k)',', (u32)k)')) for a,b in mk1(48,1,243,196)]
A('00a582d4','Ob* o, void* k, void* x','P2ObPvS1_',O,'int',300)

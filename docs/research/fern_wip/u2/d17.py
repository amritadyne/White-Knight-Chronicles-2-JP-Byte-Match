exec(open(__import__('os').environ['S']+'/u2/d15.py').read().split("from collections")[0])
e=EE('sgxfilestr.c',728,'invalid replace file stream functions\\n')
CK='p->m_4 && p->m_20 && p->m_28 && p->m_32 && p->m_36'
O=[]
A=[('','(*(V9*)((u32)&g_01534b84_ + 100))'),('','(*(V9*)((int)&g_01534b84_ + 100))'),('','(*(V9*)((char*)&g_01534b84_ + 100))'),('','(*(V9*)(void*)&g_01534b84_.m_100)'),('','(*(V9*)(u32)&g_01534b84_.m_100)'),('static inline V9* gd() { return &g_01534b84_.m_100; }\n','(*gd())')]
for ih,D in A:
 for fl in ('','int'):
  h=H0
  if fl: h=h.replace('void *m_0, *m_4, *m_8, *m_12, *m_16, *m_20, *m_24, *m_28, *m_32, *m_36;','int m_0, m_4, m_8, m_12, m_16, m_20, m_24, m_28, m_32, m_36;')
  for cp in ('D = *p;','memcpy(&D, p, 40);','cpy(&D, p);','V9* d = &D; *d = *p;','V9* d = &D; d->m_0 = p->m_0; d->m_4 = p->m_4; d->m_8 = p->m_8; d->m_12 = p->m_12; d->m_16 = p->m_16; d->m_20 = p->m_20; d->m_24 = p->m_24; d->m_28 = p->m_28; d->m_32 = p->m_32; d->m_36 = p->m_36;'):
   for ze in ('memset(&D, 0, 40);','V9 z = {0}; D = z;','V9* q = &D; memset(q, 0, 40);','V9* q = &D; q->m_0 = q->m_4 = q->m_8 = q->m_12 = q->m_16 = q->m_20 = q->m_24 = q->m_28 = q->m_32 = q->m_36 = 0;','V9* q = &D; q->m_0 = 0; q->m_4 = 0; q->m_8 = 0; q->m_12 = 0; q->m_16 = 0; q->m_20 = 0; q->m_24 = 0; q->m_28 = 0; q->m_32 = 0; q->m_36 = 0;'):
    for f_ in ('if (p) { if (K) { P } else { E } } else { Z }','if (!p) { Z } else if (K) { P } else { E }','if (!p) { Z return; } if (K) { P return; } E'):
     O.append((h+ih+'static inline void cpy(V9* d, const V9* s) { *d = *s; }\n',f_.replace('K',CK).replace('P',cp.replace('D',D)).replace('E',e).replace('Z',ze.replace('D',D))))
G('00a8010c','const V9* p','PK2V9',O,w=700)

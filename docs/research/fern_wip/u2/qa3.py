exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
h=open(S+'/u2/qa.h').read()
I=['static inline u32 gt(Fq* q, u32* z, u8* k, u32 n) { Es* e = &q->m_8[n]; *z = q->m_12; u32 r = e->m_0; *k = e->m_8; e->m_8 = 0; return r; }\n',
'static inline u32 gt(Bq* q, u32* z, u8* k, u32 n) { *z = q->m_12; Es* e = &q->m_8[n]; u32 r = e->m_0; *k = e->m_8; e->m_8 = 0; return r; }\n',
'static inline u32 gt(Bq* q, u32* z, u8* k, int n) { *z = q->m_12; Es* e = q->m_8 + n; *k = e->m_8; e->m_8 = 0; return e->m_0; }\n']
O=[]
for i in I:
 for b in ('u32 r = 0; *z = 0; u32 n = (q->m_24 + 1) % q->m_0; if (n != q->m_28) { *ix = n; r = gt(q, z, k, n); }','u32 r; *z = 0; u32 n = (q->m_24 + 1) % q->m_0; if (n == q->m_28) r = 0; else { *ix = n; r = gt(q, z, k, n); }'):
  O.append((h+i,'fn_0105af08(&q->m_32, 0); %s fn_0105af28(&q->m_32); return r;'%b))
for b in ('Es* e = &q->m_8[n]; *ix = n; *z = q->m_12; u32 v = e->m_0; *k = e->m_8; r = v; e->m_8 = 0;','*ix = n; Es* e = &q->m_8[n]; *z = q->m_12; u32 v = e->m_0; *k = e->m_8; e->m_8 = 0; r = v;','*ix = n; Es* e = (Es*)((u32)q->m_8 + n * 12); *z = q->m_12; u32 v = e->m_0; *k = e->m_8; e->m_8 = 0; r = v;','*ix = n; *z = q->m_12; u32 v = q->m_8[n].m_0; *k = q->m_8[n].m_8; q->m_8[n].m_8 = 0; r = v;'):
 for nt in ('u32','int'):
  O.append((h,'fn_0105af08(&q->m_32, 0); u32 r = 0; *z = 0; %s n = (q->m_24 + 1) %% q->m_0; if (n != q->m_28) { %s } fn_0105af28(&q->m_32); return r;'%(nt,b)))
A('00b33ab4','Fq* q, u32* z, u8* k, u32* ix','P2FqPjPhS1_',O,'u32',600)

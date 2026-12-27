exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
h=open(S+'/u2/qa.h').read()
O=[]
for e in ('Es* e = &q->m_8[n]; *z = q->m_12; r = e->m_0; *k = e->m_8; e->m_8 = 0;','*z = q->m_12; r = q->m_8[n].m_0; *k = q->m_8[n].m_8; q->m_8[n].m_8 = 0;','Es& e = q->m_8[n]; *z = q->m_12; r = e.m_0; *k = e.m_8; e.m_8 = 0;'):
 for hd in ('u32 r = 0; *z = 0; u32 n = (q->m_24 + 1) % q->m_0;','*z = 0; u32 n = (q->m_24 + 1) % q->m_0; u32 r = 0;'):
  for c in ('if (n != q->m_28)','if (q->m_28 != n)'):
   O.append((h,'fn_0105af08(&q->m_32, 0); %s %s { *ix = n; %s } fn_0105af28(&q->m_32); return r;'%(hd,c,e)))
A('00b33ab4','Fq* q, u32* z, u8* k, u32* ix','P2FqPjPhS1_',O,'u32',600)
O=[]
for e in ('*ix = q->m_28; Es* e = &q->m_8[q->m_28]; *z = q->m_12; r = e->m_0; e->m_8 = 0;','*ix = q->m_28; r = q->m_8[q->m_28].m_0; *z = q->m_12; q->m_8[q->m_28].m_8 = 0;','*ix = q->m_28; Es& e = q->m_8[q->m_28]; e.m_8 = 0; *z = q->m_12; r = e.m_0;','*ix = q->m_28; *z = q->m_12; q->m_8[q->m_28].m_8 = 0; r = q->m_8[q->m_28].m_0;','*ix = q->m_28; Es& e = q->m_8[*ix]; e.m_8 = 0; *z = q->m_12; r = e.m_0;','int w = q->m_28; *ix = w; *z = q->m_12; r = q->m_8[w].m_0; q->m_8[q->m_28].m_8 = 0;'):
 for c in ('if ((q->m_28 + 1) % q->m_0 != q->m_24)','u32 n = (q->m_28 + 1) % q->m_0; if (n != q->m_24)'):
  O.append((h,'*z = 0; fn_0105af08(&q->m_32, 0); u32 r = 0; %s { %s } fn_0105af28(&q->m_32); return r;'%(c,e)))
A('00b33998','Fq* q, u32* z, u32* ix','P2FqPjS1_',O,'u32',600)

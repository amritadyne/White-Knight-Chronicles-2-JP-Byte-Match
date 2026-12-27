exec(open(__import__('os').environ['S']+'/u2/qh1.py').read().split("s=open(S+'/gm/u2_00b33d60")[0])
s=open(S+'/best/00b33998.cpp').read(); V=[]
b='*ix = q->m_28; u32 w = *ix; r = (void*)q->m_8[w].m_0; q->m_8[q->m_28].m_8 = 0; *z = q->m_12;'; assert b in s
E1=['(Es*)((w << 4) - (w << 2) + (u32)q->m_8)','(Es*)((u32)q->m_8 + (w << 4) - (w << 2))','(Es*)((u32)q->m_8 + ((w << 4) - (w << 2)))','(&q->m_8[w])','(q->m_8 + (int)w)']
E2=['(Es*)((v << 4) - (v << 2) + (u32)q->m_8)','(Es*)((u32)q->m_8 + ((v << 4) - (v << 2)))','(&q->m_8[v])']
for e1 in E1:
 for e2 in E2:
  for t in ('*ix = q->m_28; u32 w = *ix; Es* e = E1; u32 v = q->m_28; Es* g = E2; *z = q->m_12; r = (void*)e->m_0; g->m_8 = 0;','*ix = q->m_28; u32 w = *ix; r = (void*)(E1)->m_0; u32 v = q->m_28; *z = q->m_12; (E2)->m_8 = 0;','*ix = q->m_28; *z = q->m_12; u32 w = *ix; r = (void*)(E1)->m_0; u32 v = q->m_28; (E2)->m_8 = 0;','*ix = q->m_28; u32 w = *ix; Es* e = E1; *z = q->m_12; r = (void*)e->m_0; u32 v = q->m_28; (E2)->m_8 = 0;','*ix = q->m_28; u32 w = *ix; r = (void*)(E1)->m_0; u32 v = q->m_28; (E2)->m_8 = 0; *z = q->m_12;'):
   V.append(s.replace(b,t.replace('E1',e1).replace('E2',e2)))
go('00b33998',V,'u2_00b33998.cpp')
s=open(S+'/best/00b33ab4.cpp').read(); V=[]
for t in ('u32 t = e->m_0; *k = e->m_8; e->m_8 = 0; *o = t;','u32 t = e->m_0; *o = t; *k = e->m_8; e->m_8 = 0;','u32 t = e->m_0; u8 g = e->m_8; e->m_8 = 0; *k = g; *o = t;','*o = e->m_0; u8 g = e->m_8; e->m_8 = 0; *k = g;'):
 for ot in ('u32* o','void** o','char** o'):
  for mt in ('u32 m_0; int m_4','char* m_0; int m_4','void* m_0; int m_4'):
   z=s.replace('*o = e->m_0; *k = e->m_8; e->m_8 = 0;',t).replace('u32* o',ot).replace('u32 m_0; int m_4; u8 m_8',mt+'; u8 m_8')
   tt=ot[:-2]
   z=z.replace('u32 t = e->m_0;','%s t = (%s)e->m_0;'%(tt,tt)).replace('*o = e->m_0;','*o = (%s)e->m_0;'%tt).replace('u32 r = 0; *z','%s r = 0; *z'%tt).replace('return r;','return (u32)r;')
   V.append(z)
go('00b33ab4',V,'u2_00b33ab4.cpp')

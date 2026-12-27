exec(open(__import__('os').environ['S']+'/u2/qh1.py').read().split("s=open(S+'/gm/u2_00b33d60")[0])
s=open(S+'/best/00b33ab4.cpp').read(); V=[]
A0='*o = e->m_0; *k = e->m_8; e->m_8 = 0;'; assert A0 in s
C='u32 r = 0; *z = 0;'; assert C in s
for t in ('u32 t = e->m_0; *k = e->m_8; e->m_8 = 0; *o = t;','u32 t = e->m_0; *o = t; *k = e->m_8; e->m_8 = 0;','u32 t = e->m_0; u8 g = e->m_8; e->m_8 = 0; *k = g; *o = t;'):
 V.append(s.replace(A0,t))
rd=re.search(r'static inline void rd\(.*\n',s)[0]
for fn in ('static inline u32 rd(Es* e, u8* k) { u32 t = e->m_0; *k = e->m_8; e->m_8 = 0; return t; }\n','static inline void* rd(Es* e, u8* k) { void* t = (void*)e->m_0; *k = e->m_8; e->m_8 = 0; return t; }\n','static inline Es rd(Es* e, u8* k) { Es t = *e; *k = e->m_8; e->m_8 = 0; return t; }\n','static inline u32 rd(Es* e, u8* k) { *k = e->m_8; e->m_8 = 0; return e->m_0; }\n'):
 for us in ('r = rd(e, k);','r = (u32)rd(e, k);','u32 q2 = (u32)rd(e, k); r = q2;','void* q2 = (void*)rd(e, k); r = (u32)q2;','char* q2 = (char*)rd(e, k); r = (u32)q2;'):
  if 'Es rd' in fn: us=us.replace('rd(e, k)','rd(e, k).m_0')
  V.append(s.replace(rd,fn).replace('rd(e, &r, k);',us))
  V.append(s.replace(rd,fn).replace('rd(e, &r, k);',us).replace('u32 r = 0; *z = 0;','void* r = 0; *z = 0;').replace(' r = ',' r = (void*)').replace('void* r = (void*)0','void* r = 0').replace('return r;','return (u32)r;'))
go('00b33ab4',V,'u2_00b33ab4.cpp')
s=open(S+'/keep/hj_00b33998.cpp').read(); V=[]
b='*z = q->m_12;'
for x in ('u32 zz = q->m_12;','int zz = q->m_12;'):
  i=s.index('void* f(')
  V.append(s[:i]+s[i:].replace(b,x,1).replace('fn_0105af28',' *z = zz; fn_0105af28',1))
V.append(s.replace('u32* z, u32* ix','int* z, u32* ix').replace('PjS1_','PiPj')); V.append(s.replace('u8 m_8;','s8 m_8;')); V.append(s.replace('u8 m_8;','bool m_8;')); V.append(s.replace('->m_8 = 0;','->m_8 = false;').replace('u8 m_8;','bool m_8;'))
go('00b33998',V,'u2_00b33998.cpp')

zz=open(__import__('os').environ['S']+'/u2/l1.py').read(); exec(zz.split("\nO=[]\nfor pp in (PD,)")[0])
O=[];O2=[]
PQ=PD+'struct Pq { int a, b; }; '
T=[]
for iv,qv in (('Pp i, e, q;','q'),('Pp i; Pp q __attribute__((aligned(16)));','q'),('Pp i; Pp q[2];','q[0]'),('Pp i; struct { Pp x; int y[2]; } q;','q.x'),('Pp i; struct { Pp x; int y[2]; } __attribute__((aligned(16))) q;','q.x')): T.append((iv,qv))
for iv,qv in T:
  c='i.a = Q.a; i.b = Q.b;'.replace('Q',qv)
  s=('u32 l = GX; if (!o || !r) return -21; if (a) { %s V.m_20(&i, L); while (!V.m_28(L, i)) { Un* u = V.m_32(L, i); *r = u; if (u && u->m_80 == a && u->m_20 == b) return 0; V.m_24(&%s, L, i); %s } } return -12;'%(iv,qv,c))
  O.append((UN+V(PD,'Vu','g_013547b8_','u32 g_015349c8_[]'),s.replace('L','l').replace('GX','g_015349c8_[1]').replace('V.','g_013547b8_.')))
  for bd in ('if (u && u->m_4 == p.a) n += u->m_8 != p.b;',):
   O2.append((UN+V(PQ,'Vu','g_013547b8_','u32 g_015349c8_[]'),('u32 n = 0; %s V.m_20(&i, L); while (!V.m_28(L, i)) { Un* u = V.m_32(L, i); %s V.m_24(&%s, L, i); %s } return n;'%(iv,bd,qv,c)).replace('L','g_015349c8_[1]').replace('V.','g_013547b8_.')))
go('00a58548','void* o, int a, int b, Un** r','PviiPP2Un',O,'int',1900)
go('00a58744','Pq p','2Pq',O2,'u32',900)

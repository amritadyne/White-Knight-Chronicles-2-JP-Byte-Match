exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
PC='union Pp { struct { int a, b; } s; u64 v; };'; PD='struct Pp { union { struct { int a, b; }; u64 v; }; };'
def V(pp,vt,g,g2): return pp+('struct %s { int z[4]; void* (*m_16)(u32, Pp); void (*m_20)(Pp*, u32); void (*m_24)(Pp*, u32, Pp); int (*m_28)(u32, Pp); Un* (*m_32)(u32, Pp); }; extern "C" { extern const %s %s; extern %s; }\n'%(vt,vt,g,g2))
UN='struct Un { int m_0, m_4, m_8; int z[2]; int m_20; char y[56]; int m_80; }; '
CP=('i.a = n.a; i.b = n.b;','i = n;')
O=[];O2=[]
PQ=PD+'struct Pq { int a, b; }; '
T=[]
for iv,qv in (('Pp i, e, q;','q'),('Pp i; Pp q __attribute__((aligned(16)));','q'),('Pp i; Pp q[2];','q[0]'),('Pp i; struct { Pp x; int y[2]; } q;','q.x'),('Pp i; struct { Pp x; int y[2]; } __attribute__((aligned(16))) q;','q.x')): T.append((iv,qv))
for iv,qv in T:
  c='i.a = Q.a; i.b = Q.b;'.replace('Q',qv)
  s=('u32 l = GX; if (!o || !r) return -21; if (a) { %s V.m_20(&i, L); while (!V.m_28(L, i)) { Un* u = V.m_32(L, i); *r = u; if (u && u->m_80 == a && u->m_20 == b) return 0; V.m_24(&%s, L, i); %s } } return -12;'%(iv,qv,c))
  O.append((UN+V(PD,'Vu','g_013547b8_','u32 g_015349c8_[]'),s.replace('L','l').replace('GX','g_015349c8_[1]').replace('V.','g_013547b8_.')))
  for bd in ('if (u && u->m_4 == p.a) n += u->m_8 == p.b;',):
   O2.append((UN+V(PQ,'Vu','g_013547b8_','u32 g_015349c8_[]'),('u32 n = 0; %s V.m_20(&i, L); while (!V.m_28(L, i)) { Un* u = V.m_32(L, i); %s V.m_24(&%s, L, i); %s } return n;'%(iv,bd,qv,c)).replace('L','g_015349c8_[1]').replace('V.','g_013547b8_.')))
go('00a58744','Pq p','2Pq',O2,'u32',900)
def W(ob): return PQ+'struct Ob; struct Vt { int z[3]; void (*m_12)(u32, Pp); Ob* (*m_16)(u32, Pp); int y[2]; s64 (*m_28)(u32, Pp); int x; void (*m_36)(Pp*, u32); }; struct Gq { int z[3]; u32 m_12; }; extern "C" { extern const Vt g_01354784_; extern u32 g_015349d0_[]; extern Gq g_01534a64_; }\n'+ob
K=lambda s: s.replace('V.','g_01354784_.').replace('H.','g_01534a64_.').replace('G.b','g_015349d0_[1]').replace('G.a','g_015349d0_[0]')
OB='struct Ob { char z[104]; Pq m_104; int m_112, y; int m_120, m_124, m_128, m_132; int m_136, m_140, m_144; char w[3052]; Pq m_3200; }; struct Ia { int a, b, c, d; int e, f, g; };\n'
MK='static inline Pp mk(Pq a) { Pp r; r.v = ((u64)(u32)a.a << 32) | (u32)a.b; return r; }\n'
MK2='static inline Pp mk(Pq a) { Pp r; r.a = a.a; r.b = a.b; return r; }\n'
O=[]
for m in (MK,MK2):
 for c in ('q->m_3200.b = id.b; q->m_3200.a = id.a; p->m_104.b = i.b; p->m_104.a = i.a;','q->m_3200.a = id.a; q->m_3200.b = id.b; p->m_104.a = i.a; p->m_104.b = i.b;','q->m_3200 = id; p->m_104.a = i.a; p->m_104.b = i.b;'):
  for rr in ('if (V.m_16(H.m_12, mk(p->m_104))) return -1; Pp i; V.m_36(&i, H.m_12); Ob* q = V.m_16(H.m_12, i); if (!q) return -1; %s return 0;',):
   O.append((W(OB)+m,K(rr%c)))
go('00a5d7f8','Ob* p, Pq id','P2Ob2Pq',O,'int',900)
O=[]
for s64r in ('s64','int'):
 for cp in ('p->m_120 = a->a; p->m_124 = a->b; p->m_128 = a->c; p->m_132 = a->d; p->m_136 = a->e; p->m_140 = a->f; p->m_144 = a->g; p->m_112 = e;','*(Ib*)&p->m_120 = *(const Ib*)a; *(Ic*)&p->m_136 = *(const Ic*)&a->e; p->m_112 = e;','p->m_112 = e; *(Ib*)&p->m_120 = *(const Ib*)a; *(Ic*)&p->m_136 = *(const Ic*)&a->e;'):
  for q in ('o->a = i.a; o->b = i.b; Pq j; j.a = i.a; j.b = i.b;','Pq j; j.a = i.a; j.b = i.b; *o = j;'):
   O.append((W(OB+'struct Ib { int v[4]; }; struct Ic { int v[3]; };\n').replace('s64 (*m_28)',s64r+' (*m_28)')+stub('int','stub_00a5d7f8','Ob*, Pq'),K('int r = -21; if (!a) return r; if (!o) return r; r = -23; Pp i; V.m_36(&i, G.b); %s e = V.m_28(G.b, i); if (e) return r; r = -10; Ob* p = V.m_16(G.b, i); if (p) { %s %s r = stub_00a5d7f8(p, j); if (r == 0) return r; } V.m_12(G.b, i); return r;'%(s64r,cp,q))))
go('00a5b6e8','const Ia* a, Pq* o','PK2IaP2Pq',O,'int',900)

exec(open(__import__('os').environ['S']+'/u2/f2.py').read())
PDS=['struct Pp { union { struct { int a, b; }; u64 v; } __attribute__((packed, aligned(4))); } __attribute__((packed, aligned(4)));','struct Pp { int a, b; };','struct Pp { int v[2]; };','struct Pp { u32 a, b; } __attribute__((aligned(4)));','union Pp { struct { int a, b; }; u8 v[8]; };','union Pp { struct { int a, b; }; char c; };','struct Pp { struct { int a, b; }; u8 e[0]; };']
O=[]
for pd in PDS:
 PQ=pd
 h=W(OB).replace('Pq','Pp')
 g=lambda s: s if 'int v[2]' not in pd else s.replace('.a','.v[0]').replace('.b','.v[1]')
 for rr in ('Pp i; int r = 0; Ob* q; if (V.m_16(H.m_12, p->m_104)) goto er; V.m_36(&i, H.m_12); q = V.m_16(H.m_12, i); if (!q) goto er; q->m_3200 = id; p->m_104 = i; return 0; er: return -1;','Pp i; if (V.m_16(H.m_12, p->m_104)) return -1; V.m_36(&i, H.m_12); Ob* q = V.m_16(H.m_12, i); if (!q) return -1; q->m_3200 = id; p->m_104 = i; return 0;'):
  O.append((h,K(rr)))
go('00a5d7f8','Ob* p, Pp id','P2Ob2Pp',O,'int',1200)
O=[]
for pd in PDS:
 PQ=pd
 h=W(OB).replace('Pq','Pp')+'struct Ib { int v[4]; }; struct Id { int v[7]; };\n'+stub('int','stub_00a5d7f8','Ob*, Pp')
 for cp in ('*(Ib*)&p->m_120 = *(const Ib*)a; p->m_136 = a->e; p->m_140 = a->f; p->m_144 = a->g; p->m_112 = e;','*(Id*)&p->m_120 = *(const Id*)a; p->m_112 = e;'):
  O.append((h,K('int r = -21; if (!a) return r; if (!o) return r; r = -23; Pp i; V.m_36(&i, G.b); s64 e = V.m_28(G.b, i); if (e) return r; r = -10; Ob* p = V.m_16(G.b, i); if (p) { %s *o = i; r = stub_00a5d7f8(p, i); if (r == 0) return r; } V.m_12(G.b, i); return r;'%cp)))
  O.append((h,K('int r = -21; if (!a) return r; if (!o) return r; r = -23; Pp i; V.m_36(&i, G.b); s64 e = V.m_28(G.b, i); if (e) return r; r = -10; Ob* p = V.m_16(G.b, i); if (p) { %s *o = i; r = stub_00a5d7f8(p, *o); if (r == 0) return r; } V.m_12(G.b, i); return r;'%cp)))
go('00a5b6e8','const Ia* a, Pp* o','PK2IaP2Pp',O,'int',900)

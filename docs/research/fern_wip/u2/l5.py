exec(open(__import__('os').environ['S']+'/u2/f2.py').read())
O=[]
for cc in ('q->m_3200.a = id.a; q->m_3200.b = id.b; p->m_104.b = i.b; p->m_104.a = i.a;','q->m_3200 = id; p->m_104 = *(Pq*)&i;'):
  for rr in ('Pp i; if (V.m_16(H.m_12, A1)) goto er; V.m_36(&i, H.m_12); { Ob* q = V.m_16(H.m_12, i); if (!q) goto er; %s return 0; } er: return -1;','Pp i; Ob* q; int r; if (V.m_16(H.m_12, A1)) goto er; V.m_36(&i, H.m_12); q = V.m_16(H.m_12, i); r = 0; if (!q) goto er; %s goto out; er: r = -1; out: return r;','Pp i; if (!V.m_16(H.m_12, A1)) { V.m_36(&i, H.m_12); Ob* q = V.m_16(H.m_12, i); if (q) { %s return 0; } } return -1;','Pp i; int r = 0; if (V.m_16(H.m_12, A1)) r = -1; else { V.m_36(&i, H.m_12); Ob* q = V.m_16(H.m_12, i); if (q) { %s } else r = -1; } return r;','Pp i; int r = 0; Ob* q; if (V.m_16(H.m_12, A1) || (V.m_36(&i, H.m_12), !(q = V.m_16(H.m_12, i)))) r = -1; else { %s } return r;'):
   O.append((W(OB)+MK,K((rr%cc).replace('A1','mk(p->m_104)'))))
go('00a5d7f8','Ob* p, Pq id','P2Ob2Pq',O,'int',1200)
O=[]
import itertools
for cp in ('*(Ib*)&p->m_120 = *(const Ib*)a; p->m_136 = a->e; p->m_140 = a->f; p->m_144 = a->g; p->m_112 = e;','*(Ib*)&p->m_120 = *(const Ib*)a; p->m_112 = e; p->m_136 = a->e; p->m_140 = a->f; p->m_144 = a->g;','p->m_112 = e; *(Ib*)&p->m_120 = *(const Ib*)a; p->m_136 = a->e; p->m_140 = a->f; p->m_144 = a->g;','p->m_112 = e; *(Id*)&p->m_120 = *(const Id*)a;','*(Id*)&p->m_120 = *(const Id*)a; p->m_112 = e;'):
  for q in ('o->a = i.a; o->b = i.b;','*o = *(Pq*)&i;'):
   for al in ('','__attribute__((may_alias)) '):
    for nv in ('int v[7]','int v[4]; int w[3]','int a,b,c,d,e,f,g'):
     O.append((W(OB+'struct %sIb { int v[4]; }; struct %sId { %s; };\n'%(al,al,nv))+stub('int','stub_00a5d7f8','Ob*, u64'),K('int r = -21; if (!a) return r; if (!o) return r; r = -23; Pp i; V.m_36(&i, G.b); s64 e = V.m_28(G.b, i); if (e) return r; r = -10; Ob* p = V.m_16(G.b, i); if (p) { %s %s r = stub_00a5d7f8(p, (u32)i.b | ((u64)(u32)i.a << 32)); if (r == 0) return r; } V.m_12(G.b, i); return r;'%(cp,q))))
go('00a5b6e8','const Ia* a, Pq* o','PK2IaP2Pq',O,'int',900)

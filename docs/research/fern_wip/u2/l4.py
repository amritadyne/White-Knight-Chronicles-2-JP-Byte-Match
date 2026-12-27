exec(open(__import__('os').environ['S']+'/u2/f2.py').read())
O=[]
for pt in ('Pp','u64'):
 h=W(OB); m=MK
 a1='mk(p->m_104)' if pt=='Pp' else '(u32)p->m_104.b | ((u64)(u32)p->m_104.a << 32)'
 if pt=='u64': h=h.replace('(*m_16)(u32, Pp)','(*m_16)(u32, u64)'); m=''
 iv='i' if pt=='Pp' else 'i.v'
 for c in ('q->m_3200.a = id.a; q->m_3200.b = id.b; p->m_104.a = i.a; p->m_104.b = i.b;','q->m_3200 = id; p->m_104.a = i.a; p->m_104.b = i.b;','q->m_3200 = id; p->m_104 = *(Pq*)&i;'):
  for rr in ('if (V.m_16(H.m_12, A1)) return -1; Pp i; V.m_36(&i, H.m_12); Ob* q = V.m_16(H.m_12, IV); if (!q) return -1; %s return 0;','Pp i; int r = -1; if (!V.m_16(H.m_12, A1)) { V.m_36(&i, H.m_12); Ob* q = V.m_16(H.m_12, IV); r = 0; if (!q) r = -1; else { %s } } return r;','Pp i; int r; if (V.m_16(H.m_12, A1)) { r = -1; } else { V.m_36(&i, H.m_12); Ob* q = V.m_16(H.m_12, IV); if (q) { %s r = 0; } else r = -1; } return r;'):
   O.append((h+m,K((rr%c).replace('A1',a1).replace('IV',iv))))
go('00a5d7f8','Ob* p, Pq id','P2Ob2Pq',O,'int',900)
O=[]
for cp in ('p->m_120 = a->a; p->m_124 = a->b; p->m_128 = a->c; p->m_132 = a->d; p->m_136 = a->e; p->m_140 = a->f; p->m_144 = a->g; p->m_112 = e;','*(Ib*)&p->m_120 = *(const Ib*)a; *(Ic*)&p->m_136 = *(const Ic*)&a->e; p->m_112 = e;','*(Id*)&p->m_120 = *(const Id*)a; p->m_112 = e;'):
  for q in ('o->a = i.a; o->b = i.b;','*o = *(Pq*)&i;'):
   for al in ('','__attribute__((may_alias)) '):
    O.append((W(OB+'struct %sIb { int v[4]; }; struct %sIc { int v[3]; }; struct %sId { int v[7]; };\n'%(al,al,al))+stub('int','stub_00a5d7f8','Ob*, u64'),K('int r = -21; if (!a) return r; if (!o) return r; r = -23; Pp i; V.m_36(&i, G.b); s64 e = V.m_28(G.b, i); if (e) return r; r = -10; Ob* p = V.m_16(G.b, i); if (p) { %s %s r = stub_00a5d7f8(p, (u32)i.b | ((u64)(u32)i.a << 32)); if (r == 0) return r; } V.m_12(G.b, i); return r;'%(cp,q))))
go('00a5b6e8','const Ia* a, Pq* o','PK2IaP2Pq',O,'int',900)

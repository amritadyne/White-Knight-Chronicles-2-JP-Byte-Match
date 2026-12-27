exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
PC='union Pp { struct { int a, b; } s; u64 v; };'; PD='struct Pp { union { struct { int a, b; }; u64 v; }; };'
def V(pp,vt,g,g2): return pp+('struct %s { int z[4]; void* (*m_16)(u32, Pp); void (*m_20)(Pp*, u32); void (*m_24)(Pp*, u32, Pp); int (*m_28)(u32, Pp); Un* (*m_32)(u32, Pp); }; extern "C" { extern const %s %s; extern %s; }\n'%(vt,vt,g,g2))
UN='struct Un { int m_0, m_4, m_8; int z[2]; int m_20; char y[56]; int m_80; }; '
CP=('i.a = n.a; i.b = n.b;','i = n;')
O=[]
for pp in (PD,):
 for c in CP:
  for L in ('u32','void*'):
   O.append((UN+'struct Gq { int z[3]; %s m_12; }; '%L+V(pp,'Vt','g_01354784_','Gq g_01534a64_').replace('void (*m_24)(Pp*, u32, Pp)','void (*m_24)(Pp*, u32)').replace('Un* (*m_32)(','void (*m_32)(Pp*, ').replace('u32',L)+stub('void','stub_00a5c778','void*'),('Pp i, n; V.m_24(&i, L); while (!V.m_28(L, i)) { V.m_32(&n, L, i); void* t = V.m_16(L, i); if (t) stub_00a5c778(t); %s }'%c).replace('L','g_01534a64_.m_12').replace('V.','g_01354784_.')))
go('00a5c8a8','','v',O,'void',900)
O=[]
for c in CP:
 for d in ('Pp i, n; V.m_20(&i, L); while (!V.m_28(L, i)) { Un* u = V.m_32(L, i); *r = u; if (u && u->m_80 == a && u->m_20 == b) return 0; V.m_24(&n, L, i); %s } return -12;'%c,):
  for p in ('u32 l = GX; if (!o || !r) return -21; if (!a) return -12; ','void* l = (void*)GX; if (!o || !r) return -21; if (!a) return -12; ','u32 l = GX; if (!o || !r) return -21; if (a) { D } return -12;'):
   s=(p.replace('D',d.replace(' return -12;','')) if 'D' in p else p+d)
   if 'void* l' in s: s=s.replace('(L','((u32)L').replace(', L',', (u32)L')
   O.append((UN+V(PD,'Vu','g_013547b8_','u32 g_015349c8_[]'),s.replace('L','l').replace('GX','g_015349c8_[1]').replace('V.','g_013547b8_.')))
go('00a58548','void* o, int a, int b, Un** r','PviiPP2Un',O,'int',900)
O=[]
for c in CP:
 for bd in ('if (u && u->m_4 == p.a) n += u->m_8 != p.b;','if (u && u->m_4 == p.a && u->m_8 != p.b) n++;'):
  O.append((UN+V(PD,'Vu','g_013547b8_','u32 g_015349c8_[]'),('u32 n = 0; Pp i, q; V.m_20(&i, L); while (!V.m_28(L, i)) { Un* u = V.m_32(L, i); %s V.m_24(&q, L, i); %s } return n;'%(bd,c.replace('n','q'))).replace('L','g_015349c8_[1]').replace('V.','g_013547b8_.')))
go('00a58744','Pp p','2Pp',O,'u32',900)

exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
def V(vt,g,g2,l='u32'): return 'struct Pp { union { struct { int a, b; }; u64 v; }; };'+('struct %s { int z[4]; void* (*m_16)(L, Pp); Pp (*m_20)(L); Pp (*m_24)(L, Pp); int (*m_28)(L, Pp); Un* (*m_32)(L, Pp); }; extern "C" { extern const %s %s; extern %s; }\n'%(vt,vt,g,g2)).replace('L',l)
UN='struct Un { int m_0, m_4, m_8; int z[2]; int m_20; char y[56]; int m_80; }; '
CP=('i = n;','i.a = n.a; i.b = n.b;')
O=[]
for c in CP:
 for d in ('Pp i, n; i = V.m_24(L);','Pp i = V.m_24(L); Pp n;','Pp n; Pp i = V.m_24(L);'):
  O.append((UN+'struct Gq { int z[3]; u32 m_12; }; '+V('Vt','g_01354784_','Gq g_01534a64_').replace('Pp (*m_24)(u32, Pp)','Pp (*m_24)(u32)').replace('Un* (*m_32)','Pp (*m_32)')+stub('void','stub_00a5c778','void*'),(d+' while (!V.m_28(L, i)) { n = V.m_32(L, i); void* t = V.m_16(L, i); if (t) stub_00a5c778(t); %s }'%c).replace('L','g_01534a64_.m_12').replace('V.','g_01354784_.')))
go('00a5c8a8','','v',O,'void',900)
O=[]
for c in CP:
 for d in ('Pp n; Pp i = V.m_20(L); while (!V.m_28(L, i)) { Un* u = V.m_32(L, i); *r = u; if (u && u->m_80 == a && u->m_20 == b) return 0; n = V.m_24(L, i); %s } return -12;'%c,'Pp n; Pp i = V.m_20(L); while (!V.m_28(L, i)) { Un* u = V.m_32(L, i); if ((*r = u) && u->m_80 == a && u->m_20 == b) return 0; n = V.m_24(L, i); %s } return -12;'%c):
  for p in ('u32 l = GX; if (!o || !r) return -21; if (!a) return -12; ','u32 l = GX; if (!o) return -21; if (!r) return -21; if (!a) return -12; '):
   O.append((UN+V('Vu','g_013547b8_','u32 g_015349c8_[]'),(p+d).replace('L','l').replace('GX','g_015349c8_[1]').replace('V.','g_013547b8_.')))
go('00a58548','void* o, int a, int b, Un** r','PviiPP2Un',O,'int',900)
O=[]
for c in CP:
 for bd in ('if (u && u->m_4 == p.a) n += u->m_8 != p.b;','if (u && u->m_4 == p.a && u->m_8 != p.b) n++;'):
  O.append((UN+V('Vu','g_013547b8_','u32 g_015349c8_[]'),('u32 n = 0; Pp q; Pp i = V.m_20(L); while (!V.m_28(L, i)) { Un* u = V.m_32(L, i); %s q = V.m_24(L, i); %s } return n;'%(bd,c.replace('n','q'))).replace('L','g_015349c8_[1]').replace('V.','g_013547b8_.')))
go('00a58744','Pp p','2Pp',O,'u32',900)

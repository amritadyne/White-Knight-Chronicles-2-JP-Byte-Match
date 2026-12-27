exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
h=AD+SY%'Ad'+R8b+IN5+U('00a527d8','Sy*, int, int')+U('00a54084','Sy*')+U('00a54608','Sy*')
F='{ u32 r = stub_00a527d8(s, 1, 0); if (r) return r; return %d; }'
G2='{ u32 r = stub_00a527d8(q, 1, 0); if (r) return r; return %d; }'
O=[]
A='%s if (!stub_00a5265c(s->m_120)) return 52013; fn_00a40130(p, &t); if (t & 2) %s int need = 1; if (t & 4) { fn_00a401d8(p + 1, &x); need = 3; if (x > 1603) %s } '
for v in ('u8 t; u16 x = 0;','u16 x = 0; u8 t;'):
 a=(A%(v,F,F)).replace('%d','52008')
 O.append((h+'static inline u32 fin(Sy* q, int a, int n) { if (a != n) %s return stub_00a54084(q); }\n'%G2.replace('%d','52018'),a+'u32 r = fin(s, need, n); if (r) return r; s->m_8 = 4; return 0;'))
 O.append((h+'static inline u32 fin(Sy* q, int a, int n) { if (a != n) %s u32 r = stub_00a54084(q); if (r) return r; q->m_8 = 4; return 0; }\n'%G2.replace('%d','52018'),a+'return fin(s, need, n);'))
 O.append((h,a.replace('int need','Sy* q = s; int need')+'if (need != n) %s u32 r = stub_00a54084(q); if (r) return r; s->m_8 = 4; return 0;'%G2.replace('%d','52018')))
 O.append((h,'Sy* q = s; '+a+'if (need != n) %s u32 r = stub_00a54084(q); if (r) return r; s->m_8 = 4; return 0;'%G2.replace('%d','52018')))
go('00a540fc','Sy* s, int, const u8* p, int n','P2SyiPKhi',O,'u32',700)
B=('u16 x = 0; if (!stub_00a5265c(s->m_120)) return 52013; %sfn_00a401d8(p, &x); if (x != 112) %s fn_00a401d8(p + 2, &x); if (x) %s if (n != 4) %s u32 r = stub_00a54608(q); if (r) return r; ')
O=[]
for z in ('s->m_8 = 4; return 0;','s->m_8 = n; return 0;','s->m_8 = n; return r;'):
 b=(B%('',F,G2,G2)).replace('%d','52008',2).replace('%d','52018')+z
 O.append((h,'Sy* q = s; '+b)); O.append((h,b.replace('fn_00a401d8(p,','Sy* q = s; fn_00a401d8(p,'))); O.append((h,b.replace('fn_00a401d8(p + 2','Sy* q = s; fn_00a401d8(p + 2')))
 O.append((h+'static inline u32 fin(Sy* q, u16 x, int n) { if (x) %s if (n != 4) %s return stub_00a54608(q); }\n'%(G2.replace('%d','52008'),G2.replace('%d','52018')),b.split('fn_00a401d8(p + 2, &x);')[0]+'fn_00a401d8(p + 2, &x); u32 r = fin(s, x, n); if (r) return r; '+z))
go('00a5470c','Sy* s, int, const u8* p, int n','P2SyiPKhi',O,'u32',700)
# SQCollectable_14/15 region
PP='struct Pp { int a, b; }; struct Vt { int z[4]; void* (*m_16)(void*, Pp); Pp (*m_20)(void*, void*); Pp (*m_24)(void*); int (*m_28)(void*, Pp); Pp (*m_32)(void*, Pp); }; '
V2='struct Pp { int a, b; }; struct Un { int m_0, m_4, m_8; int z[2]; int m_20; char y[56]; int m_80; }; struct Vu { int z[5]; Pp (*m_20)(void*); Pp (*m_24)(void*, Pp); int (*m_28)(void*, Pp); Un* (*m_32)(void*, Pp); }; extern "C" { extern Vu g_013547b8_; extern %s; }\n'
O=[]
for gg,gx in (('void* g_015349c8_[]','g_015349c8_[1]'),('Gg g_015349c8_','g_015349c8_.b')):
 for b in ('if (!o || !r) return -21; void* l = GX; if (!a) return -12; for (Pp i = V.m_20(l); !V.m_28(l, i); i = V.m_24(l, i)) { Un* u = V.m_32(l, i); *r = u; if (u && u->m_80 == a && u->m_20 == b) return 0; } return -12;','void* l = GX; if (!o || !r) return -21; if (!a) return -12; for (Pp i = V.m_20(l); !V.m_28(l, i); i = V.m_24(l, i)) { Un* u = V.m_32(l, i); *r = u; if (u && u->m_80 == a && u->m_20 == b) return 0; } return -12;'):
  O.append((('struct Gg { void *a, *b; }; ' if 'Gg' in gg else '')+V2%gg,b.replace('GX',gx).replace('V.','g_013547b8_.')))
go('00a58548','void* o, int a, int b, Un** r','PviiPP2Un',O,'int',900)
O=[]
for gg,gx in (('void* g_015349c8_[]','g_015349c8_[1]'),('Gg g_015349c8_','g_015349c8_.b')):
 for c in ('n += u->m_8 != p.b;','if (u->m_8 != p.b) n++;'):
  for pt in ('Pp p',):
   O.append((('struct Gg { void *a, *b; }; ' if 'Gg' in gg else '')+V2%gg,'u32 n = 0; for (Pp i = V.m_20(GX); !V.m_28(GX, i); i = V.m_24(GX, i)) { Un* u = V.m_32(GX, i); if (u && u->m_4 == p.a) %s } return n;'.replace('GX',gx).replace('V.','g_013547b8_.')%c))
go('00a58744','Pp p','2Pp',O,'u32',900)

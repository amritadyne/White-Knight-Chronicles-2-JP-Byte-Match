exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
V2='struct Pp { int a, b; }; struct Un { int m_0, m_4, m_8; int z[2]; int m_20; char y[56]; int m_80; }; struct Vu { int z[5]; Pp (*m_20)(void*); Pp (*m_24)(void*, Pp); int (*m_28)(void*, Pp); Un* (*m_32)(void*, Pp); }; extern "C" { extern const Vu g_013547b8_; extern %s; }\n'
O=[]
loops=['for (Pp i = V.m_20(l); !V.m_28(l, i); i = V.m_24(l, i)) { BODY }','Pp i = V.m_20(l); while (!V.m_28(l, i)) { BODY i = V.m_24(l, i); }','Pp i; for (i = V.m_20(l); !V.m_28(l, i); i = V.m_24(l, i)) { BODY }']
for gg,gx in (('void* g_015349c8_[]','g_015349c8_[1]'),):
 for lp in loops:
  for pre in ('void* l = GX; if (!o || !r) return -21; if (!a) return -12; ','if (!o || !r) return -21; if (!a) return -12; void* l = GX; '):
   for bd in ('Un* u = V.m_32(l, i); *r = u; if (u && u->m_80 == a && u->m_20 == b) return 0;','*r = V.m_32(l, i); if (*r && (*r)->m_80 == a && (*r)->m_20 == b) return 0;'):
    O.append((V2%gg,(pre+lp.replace('BODY',bd)+' return -12;').replace('GX',gx).replace('V.','g_013547b8_.')))
go('00a58548','void* o, int a, int b, Un** r','PviiPP2Un',O,'int',900)
O=[]
for lp in loops:
 for bd in ('Un* u = V.m_32(l, i); if (u && u->m_4 == p.a) n += u->m_8 != p.b;','Un* u = V.m_32(l, i); if (u && u->m_4 == p.a && u->m_8 != p.b) n++;'):
  O.append((V2%'void* g_015349c8_[]',('u32 n = 0; '+lp.replace('BODY',bd)+' return n;').replace('(l','(GX').replace('GX','g_015349c8_[1]').replace('V.','g_013547b8_.')))
go('00a58744','Pp p','2Pp',O,'u32',900)
O=[]
VV='struct Pp { int a, b; }; struct Vt { int z[4]; void* (*m_16)(void*, Pp); Pp (*m_20)(void*, void*); Pp (*m_24)(void*); int (*m_28)(void*, Pp); Pp (*m_32)(void*, Pp); }; extern "C" { extern const Vt g_01354784_; '
for gq in ('extern Gq g_01534a64_; }\n','extern Gq g_01534a64_[]; }\n'):
 for lp in ('for (Pp i = V.m_24(l); !V.m_28(l, i); i = n) { BODY }','Pp i = V.m_24(l); Pp n; while (!V.m_28(l, i)) { BODY i = n; }','Pp i, n; for (i = V.m_24(l); !V.m_28(l, i); i = n) { BODY }'):
  for bd in ('n = V.m_32(l, i); void* t = V.m_16(l, i); if (t) stub_00a5c778(t);',):
   if 'Pp n' not in lp and ', n' not in lp: bd='Pp '+bd
   if lp[0]=='f' and 'Pp' in bd: lp=lp.replace('for (Pp','Pp n; for (Pp'); bd=bd[3:]
   O.append((VV.replace('struct Vt','struct Gq { int z[3]; void* m_12; }; struct Vt')+gq+stub('void','stub_00a5c778','void*'),lp.replace('BODY',bd).replace('(l','(g_01534a64_%s.m_12'%('[0]' if '[]' in gq else '')).replace('V.','g_01354784_.')))
go('00a5c8a8','','v',O,'void',900)

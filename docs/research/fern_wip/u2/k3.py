exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
gd='extern "C" { extern Bk g_015346b8_[]; }\n'
h0='struct Bk { void (*m_0)(u32, u32); int m_4; u8 m_8; void* m_12; u32* m_16; u32 m_20, m_24; void* m_28; int m_32; int m_36; void* m_40; u32 m_44; u8 m_48; int y[5]; void* m_72; };\n'
O=[]
for pt in ('void*','void**','u32'):
 h=h0+gd+X('u32','00a40024','%s, u32'%pt)+X('void','00a4322c','')+U('00a41c5c','int, int, void (*)()')
 b='if (n > 256 || k > 256) return 2; if (g.m_8 == 1) { g.m_36++; return 0; } g.m_24 = n; g.m_20 = k; g.m_44 = a; g.m_72 = b; u32 r = F(&g.m_16, k * 4); if (r) return r; u32 m = n * k; u32 e = F(&g.m_12, m * 16); if (e) return e; e = F(&g.m_40, g.m_44 * 3); if (e) return e; e = F(&g.m_28, m * 4); if (e) return e; g.m_8 = 1; g.m_36++; e = stub_00a41c5c(2, 0, fn_00a4322c); if (e) return e; g.m_48 = r; return r;'
 for bb in (b,b.replace('g.m_8 = 1; g.m_36++; e','g.m_36++; g.m_8 = 1; e')):
  O.append((h,bb.replace('F(&g','fn_00a40024((%s)&g'%pt).replace('g.','g_015346b8_[0].')))
go('00a43094','u32 a, u32 n, u32 k, void* b','jjjPv',O,'u32',900)
h=SY%'Ad'+R8b+IN5+U('00a527d8','Sy*, int, int')+U('00a54084','Sy*')+U('00a54608','Sy*'); h=AD+h
F='{ u32 r = stub_00a527d8(s, 1, 0); if (r) return r; return %d; }'
O=[(h,('%s if (!stub_00a5265c(s->m_120)) return 52013; fn_00a40130(p, &t); if (t & 2) %s int need = 1; if (t & 4) { fn_00a401d8(p + 1, &x); need = 3; if (x > 1603) %s } if (need != n) %s u32 r = stub_00a54084(s); if (r) return r; s->m_8 = 4; return 0;'%(v,F,F,F)).replace('%d','52008',2).replace('%d','52018')) for v in ('u8 t; u16 x = 0;','u16 x = 0; u8 t;')]
go('00a540fc','Sy* s, int, const u8* p, int n','P2SyiPKhi',O,'u32',700)
B='u16 x = 0; if (!stub_00a5265c(s->m_120)) return 52013; fn_00a401d8(p, &x); if (x != 112) %s fn_00a401d8(p + 2, &x); if (x) %s if (n != 4) %s '%(F,F,F)
O=[(h,B.replace('%d','52008',2).replace('%d','52018')+e) for e in ('u32 r = stub_00a54608(s); if (r) return r; s->m_8 = 4; return 0;','u32 r = stub_00a54608(s); if (r == 0) s->m_8 = 4; return r;','u32 r = stub_00a54608(s); if (r) return r; s->m_8 = n; return 0;')]
go('00a5470c','Sy* s, int, const u8* p, int n','P2SyiPKhi',O,'u32',700)
O=[];O2=[]
for sig in range(1):
 for d8 in ('u32','int'):
  for t2 in ('u32','int'):
   for q in ('%s','const u8* q = p; %s'):
    for c3 in ('void','int','u32'):
     for r1 in ('void','int'):
      hh_=AD+SY%'Ad'+R8b.replace('void fn_00a401d8',r1+' fn_00a401d8')+X(c3,'00a3cfac','void*, const u8*')+IN5
      O.append((hh_+U('00a527d8','Sy*, %s, int'%d8)+U('00a49664','u8',t2),q%('if (!stub_00a5265c(s->m_120)) return 52013; u16 x; u8 t; fn_00a40130(p, &t); %s m = stub_00a49664(t); fn_00a401d8(p + 1, &x); s->m_116 = x; fn_00a3cfac(&s->m_108, p + 3); if (n != 19) { u32 r = stub_00a527d8(s, 1, 0); if (r) return r; return 52018; } return stub_00a527d8(s, m, 0);'%t2)))
go('00a544d0','Sy* s, int, const u8* p, int n','P2SyiPKhi',O,'u32',700)

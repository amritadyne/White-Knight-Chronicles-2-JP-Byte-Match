zz=open(__import__("os").environ["S"]+"/u2/k1.py").read(); exec(zz.split("\nO=[]\nfor t in ((")[0])
import itertools
b='if (!q || !e || e <= s || e > 0xffff) return 2; u32 er = stub_00a4a400(); if (er) return er; u32 r = 2; Cn* c = stub_00a4957c(h); if (c) { r = 52013; if (c->m_8 == 8) { u8 b[3]; Ms m; %s u8 l = (e - s) / 8 + 1; if (s) { fn_00a40114(b, l | 128); fn_00a401b4(b + 1, s); n = 3; } else { fn_00a40114(b, l); n = 1; } m.a = q; m.b = l; m.c = b; m.d = n; %s m.cnt = 2; r = c->m_152(c->m_120, 58, 0xffff, &m, 64); } } stub_00a4a448(); return r;'
go('00a4b1fc','u32 h, u32 s, u32 e, const void* q','jjjPKv',[(hh('const void*','u32',c,'struct Ty*'),b%(n,t)) for c in ('u8*',) for n in ('u32 n;','int n;','u16 n;') for t in ('m.tot = l + n;','m.tot = n + l;','m.tot = l; m.tot += n;','m.tot = m.b + n;','m.tot = m.b + m.d;')],'u32',400)
O=[]
for x in ('g.m_144 = 0; g.m_140 = 0;','g.m_140 = 0; g.m_144 = 0;'):
 for gd in GD('Gz','g_015348e4_')+('extern "C" { extern Gz g_015348e4_[]; }\n',):
  for pt in ('void*','void**','u32'):
   h='struct Gz { char z[140]; void* m_140; u32 m_144; int m_148; char m_152[20]; int m_172; }; '+CN+gd+LK+stub('void','stub_00a4a250','u32')+X('u32','00a40cb0','void*')+X('int','00a3fc2c',pt)+X('void','00a524cc','')+X('void','00a525d0','')
   O.append((h,('u32 r = stub_00a4a400(); if (r) return r; if (g.m_172 == 1) { for (u32 i = 0; i < g.m_144; i++) { Cn* c = stub_00a4957c(i); if (c) { if (c->m_136) c->m_136(i, 6); stub_00a4a250(i); } } if (g.m_140) fn_00a3fc2c(%s&g.m_140); %s fn_00a524cc(); fn_00a525d0(); } g.m_172--; stub_00a4a448(); if (g.m_172 == 0) { g.m_148 = 0; r = fn_00a40cb0(g.m_152); } return r;'%('(u32)' if pt=='u32' else '',x)).replace('g.','g_015348e4_[0].' if '[]' in gd else 'g_015348e4_.')))
go('00a4d52c','','v',O,'u32',700)
SY='struct Tt; struct Sy { u32 m_0; int m_4; int m_8; int y[14]; void* m_68; int m_72; void (*m_76)(void*, u16, u64); int x[5]; u32 m_100; u32 m_104; %s m_108; u32 m_116; Tt* m_120; };\n'
R8=X('void','00a401d8','const u8*, u16*')+X('void','00a402dc','const u8*, u32*')+X('void','00a40130','const u8*, u8*')
def D8(t='u16'): return U('00a527d8','Sy*, int, int, %s, int'%t)
IN5=stub('int','stub_00a5265c','Tt*')
AD='struct Ad { u32 a, b; }; '
O=[]
for idt in ('int',):
 for f27 in ('Sy*, int, int','Sy*, int, int, int'):
  h=AD+SY%'Ad'+R8+X('void','00a3cfac','void*, const u8*')+IN5+U('00a527d8',f27)
  ex=', o' if f27.endswith('int, int, int') else ''
  for up in ('((u64)s->m_108.a << 32) | s->m_108.b','s->m_108.b | ((u64)s->m_108.a << 32)'):
   for v in ('int need = 22; int o = 0; if (t == 8) { need = 86; o = 1; } if (need != n)','int need, o; if (t == 8) { need = 86; o = 1; } else { need = 22; o = 0; } if (need != n)'):
    O.append((h.replace('(void*, u16, u64)','(void*, u16, u64, bool)'),'if (!stub_00a5265c(s->m_120)) return 52013; u16 k; u32 l; fn_00a401d8(p, &k); fn_00a402dc(p + 2, &l); fn_00a3cfac(&s->m_108, p + 6); %s { u32 r = stub_00a527d8(s, 1, 0%s); if (r) return r; return 52018; } if (s->m_76) s->m_76(s->m_68, k, %s, o); return 0;'%(v,ex,up)))
go('00a53d40','Sy* s, int t, const u8* p, int n','P2SyiPKhi',O,'u32',700)
h=AD+SY%'Ad'+R8+X('void','00a3cfac','void*, const u8*')+IN5+U('00a527d8','Sy*, int, int')
O=[(h+X('u32','00a53ea4','Sy*').replace('extern "C" u32 fn_','extern "C" u32 fn_')+U('00a53ea4','Sy*'),b) for b in ('if (!stub_00a5265c(s->m_120)) return 52013; %s fn_00a401d8(p, &a); s->m_100 = a; fn_00a402dc(p + 2, &l); s->m_104 = l; fn_00a401d8(p + 6, &c); s->m_116 = c; fn_00a3cfac(&s->m_108, p + 8); if (n != 24) { u32 r = stub_00a527d8(s, 1, 0); if (r) return r; return 52018; } u32 e = stub_00a53ea4(s); if (e) return e; s->m_8 = 7; return 0;'%v for v in ('u16 a; u16 c; u32 l;','u16 c; u16 a; u32 l;'))]
go('00a53f38','Sy* s, int, const u8* p, int n','P2SyiPKhi',O,'u32',700)
h=SY%'u64'+R8+IN5+U('00a527d8','Sy*, int, int')+U('00a54084','Sy*')+U('00a54608','Sy*')
O=[(h,b) for b in ('%s x = 0; if (!stub_00a5265c(s->m_120)) return 52013; fn_00a40130(p, &t); if (t & 2) { u32 r = stub_00a527d8(s, 1, 0); if (r) return r; return 52008; } int need = 1; if (t & 4) { fn_00a401d8(p + 1, &x); need = 3; if (x > 1603) { u32 r = stub_00a527d8(s, 1, 0); if (r) return r; return 52008; } } if (need != n) { u32 r = stub_00a527d8(s, 1, 0); if (r) return r; return 52018; } u32 r = stub_00a54084(s); if (r) return r; s->m_8 = 4; return 0;'%v for v in ('u8 t; u16 x;','u16 x; u8 t;'))]
go('00a540fc','Sy* s, int, const u8* p, int n','P2SyiPKhi',O,'u32',700)
O=[(h,'u16 x = 0; if (!stub_00a5265c(s->m_120)) return 52013; fn_00a401d8(p, &x); if (x != 112) { u32 r = stub_00a527d8(s, 1, 0); if (r) return r; return 52008; } fn_00a401d8(p + 2, &x); if (x) { u32 r = stub_00a527d8(s, 1, 0); if (r) return r; return 52008; } if (n != 4) { u32 r = stub_00a527d8(s, 1, 0); if (r) return r; return 52018; } u32 r = stub_00a54608(s); if (r) return r; s->m_8 = n; return 0;')]
O+=[(h,O[0][1].replace('u32 r = stub_00a54608(s); if (r) return r; s->m_8 = n; return 0;','u32 r = stub_00a54608(s); if (r == 0) s->m_8 = n; return r;'))]
go('00a5470c','Sy* s, int, const u8* p, int n','P2SyiPKhi',O,'u32',700)
h=AD+SY%'Ad'+R8+X('void','00a3cfac','void*, const u8*')+IN5+U('00a527d8','Sy*, u32, int')+U('00a49664','u8')
O=[(h,'if (!stub_00a5265c(s->m_120)) return 52013; %s fn_00a40130(p, &t); u32 m = stub_00a49664(t); fn_00a401d8(p + 1, &x); s->m_116 = x; fn_00a3cfac(&s->m_108, p + 3); if (n != 19) { u32 r = stub_00a527d8(s, 1, 0); if (r) return r; return 52018; } %s'%(v,e)) for v in ('u8 t; u16 x;','u16 x; u8 t;') for e in ('return stub_00a527d8(s, m, 0);','u32 r = stub_00a527d8(s, m, 0); return r;')]
go('00a544d0','Sy* s, int, const u8* p, int n','P2SyiPKhi',O,'u32',700)

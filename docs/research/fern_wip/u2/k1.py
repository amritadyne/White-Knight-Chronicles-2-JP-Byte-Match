zz=open(__import__("os").environ["S"]+"/u2/j9.py").read(); exec(zz.split("\nO=[(CN+R8,v+")[0]); exec("def mv"+zz.split("\ndef mv")[1].split("\nfor t in TY")[0])
def hh(*t): return 'struct Ty; '+mv(*t).replace('struct Ty* m','Ty* m').replace('(*m_152)(void*','(*m_152)(Ty*')
O=[]
for t in (('const void*','u32','u8*','struct Ty*'),('void*','u32','u8*','struct Ty*')):
 for od in ('m.a = q; m.b = l; m.c = b; m.d = n; m.tot = l + n; m.cnt = 2;','m.a = q; m.c = b; m.tot = l + n; m.cnt = 2; m.b = l; m.d = n;'):
  for e in ('u32 e = stub_00a4a400(); if (e) return e; u32 r = 2;','u32 r = stub_00a4a400(); if (r) return r; r = 2;'):
   for x in ('u32 n; fn_00a40114(b, w); if (x) { fn_00a40114(b + 1, l | 128); fn_00a401b4(b + 2, x); n = 4; } else { fn_00a40114(b + 1, l); n = 2; } %s'%od,'fn_00a40114(b, w); u32 n; if (!x) { fn_00a40114(b + 1, l); n = 2; } else { fn_00a40114(b + 1, l | 128); fn_00a401b4(b + 2, x); n = 4; } %s'%od):
    body='u8 b[4]; Ms m; %s r = c->m_152(c->m_120, 47, 0xffff, &m, 64);'%x
    O.append((hh(*t),'if (w - 4 > 2) return 52000; %s Cn* c = stub_00a4957c(h); if (c) { r = 52013; if (c->m_8 == 8) { %s } } stub_00a4a448(); return r;'%(e,body)))
    O.append((hh(*t),'if (w - 4 > 2) return 52000; %s Cn* c = stub_00a4957c(h); if (c) { if (c->m_8 != 8) r = 52013; else { %s } } stub_00a4a448(); return r;'%(e,body)))
for t in ('u8','u32'): go('00a4a478','u32 h, u32 x, %s l, const void* q, u32 w'%t,'jj%sPKvj'%('h' if t=='u8' else 'j'),O,'u32',1200)
O=[]
for lt in ('u8 l','u32 l'):
 L='l' if 'u8' in lt else '(u8)l'
 for od in ('m.a = q; m.b = L; m.c = b; m.d = n; m.tot = L + n; m.cnt = 2;','m.a = q; m.c = b; m.tot = L + n; m.cnt = 2; m.b = L; m.d = n;','m.c = b; m.a = q; m.tot = L + n; m.cnt = 2; m.b = L; m.d = n;'):
  for e in ('u32 e = stub_00a4a400(); if (e) return e; u32 r = 2;','u32 r = stub_00a4a400(); if (r) return r; r = 2;'):
   b='if (!q || !e || e <= s || e > 0xffff) return 2; %s Cn* c = stub_00a4957c(h); if (c) { r = 52013; if (c->m_8 == 8) { u8 b[3]; Ms m; u32 n; %s = (e - s) / 8 + 1; if (s) { fn_00a40114(b, l | 128); fn_00a401b4(b + 1, s); n = 3; } else { fn_00a40114(b, l); n = 1; } %s r = c->m_152(c->m_120, 58, 0xffff, &m, 64); } } stub_00a4a448(); return r;'%(e,lt,od.replace('L',L))
   b=b.replace('u32 e = stub','u32 er = stub').replace('if (e) return e;','if (er) return er;')
   O.append((hh('const void*','u32','u8*','struct Ty*'),b))
go('00a4b1fc','u32 h, u32 s, u32 e, const void* q','jjjPKv',O,'u32',1200)
# 45044 etc
AB='static inline u32 ab(u32 x) { return x; }\n'
O=[(CN+LK+U('00a4a29c','u32*')+U('00a492c4','u32','Cn*')+X('void','00a4d754','Cn*')+X('void','00a525d8','Cn*'),b) for b in ('u32 e = stub_00a4a400(); if (e) return e; u32 r = stub_00a4a29c(o); if (r == 0) { Cn* c = stub_00a492c4(*o); u32 k = *(u32*)a; if (k <= 1) fn_00a4d754(c); else if (k == 2) fn_00a525d8(c); r = 3; if (c->m_132) r = c->m_132(*o, a); } stub_00a4a448(); return r;','u32 e = stub_00a4a400(); if (e) return e; u32 r = stub_00a4a29c(o); if (r == 0) { Cn* c = stub_00a492c4(*o); switch (*(u32*)a) { case 0: case 1: fn_00a4d754(c); break; case 2: fn_00a525d8(c); break; } r = 3; if (c->m_132) r = c->m_132(*o, a); } stub_00a4a448(); return r;')]
go('00a4d418','u32* o, void* a','PjPv',O,'u32',700)
O=[]
for gd in GD('Gz','g_015348e4_'):
 for fr in ('int','void'):
  h='struct Gz { char z[140]; void* m_140; u32 m_144; int m_148; char m_152[20]; int m_172; }; '+CN+gd+LK+stub('void','stub_00a4a250','u32')+X('u32','00a40cb0','void*')+X(fr,'00a3fc2c','void*')+X('void','00a524cc','')+X('void','00a525d0','')
  for l in ('for (u32 i = 0; i < g.m_144; i++) { Cn* c = stub_00a4957c(i); if (c) { if (c->m_136) c->m_136(i, 6); stub_00a4a250(i); } }',):
   O.append((h,('u32 r = stub_00a4a400(); if (r) return r; if (g.m_172 == 1) { %s if (g.m_140) fn_00a3fc2c(&g.m_140); g.m_144 = 0; g.m_140 = 0; fn_00a524cc(); fn_00a525d0(); } g.m_172--; stub_00a4a448(); if (g.m_172 == 0) { g.m_148 = 0; r = fn_00a40cb0(g.m_152); } return r;'%l).replace('g.','g_015348e4_.')))
go('00a4d52c','','v',O,'u32',700)
O=[]
D='struct Dv; '
h='struct Qk { char z[12]; int m_12; Dv* m_16; }; struct Tt { char z[12]; Qk* m_12; }; struct Ob { char z[12]; char* m_12; }; struct Sy { int m_0, m_4, m_8; char z[108]; Tt* m_120; Ob* m_124[2]; };\n'
for fr in ('int','void'):
 O.append((D+h+X('u32','00a3ca70','Dv*, int*')+X(fr,'00a442bc','void*')+stub('void','stub_00a4f28c','Sy*'),'int n = 0; u32 r = fn_00a3ca70(s->m_120->m_12->m_16, &n); if (r == 0 && n) { for (u32 i = 0; i < 2; i++) { Ob* o = s->m_124[i]; if (o) { fn_00a442bc(o->m_12 + 20); fn_00a442bc(o->m_12 + 28); fn_00a442bc(o->m_12 + 40); } } if (s->m_8 == 2) { stub_00a4f28c(s); s->m_8 = 12; } } return r;'))
go('00a4f7a4','Sy* s','P2Sy',O,'u32',700)
h='struct Kk { int z; int m_4; char y[4]; int m_12; }; struct Ob { char z[4]; int m_4; int y; Kk* m_12; }; struct Sy { int m_0; int* m_4; int m_8, m_12; char z[84]; int m_100; int m_104; char m_108[12]; void* m_120; int m_124; Ob* m_128; };\n'
O=[(h+X('void','00a3cfac','void*, const u8*')+R8+U('00a4fc08','Sy*, Ob*'),b) for b in ('if (s->m_12 != 1) return 3; Ob* o = s->m_128; if (!o) return 3; if (n <= 15) return 52000; fn_00a3cfac(&o->m_12->m_4, p); if (n <= 17) return 52000; u16 k; fn_00a401d8(p + 16, &k); o->m_12->m_12 = k; if (!k) return 52000; o->m_4 = 1; u32 r = stub_00a4fc08(s, o); if (r) return r; s->m_8 = 6; return r;','int q = s->m_12; if (q != 1) return 52000; Ob* o = s->m_128; if (!o) return 3; if (n <= 15) return 52000; fn_00a3cfac(&o->m_12->m_4, p); if (n <= 17) return 52000; u16 k; fn_00a401d8(p + 16, &k); o->m_12->m_12 = k; if (!k) return 52000; o->m_4 = q; u32 r = stub_00a4fc08(s, o); if (r) return r; s->m_8 = 6; return r;')]
go('00a511c0','Sy* s, int, const u8* p, u32 n','P2SyiPKhj',O,'u32',700)
O=[(h+X('void','00a3cfac','void*, const u8*')+R8+U('00a4ef04','void*, int, u16, void*, int, int'),'%s if (s->m_8 != 6 || s->m_12 != 1 || n <= 1) return 52000; fn_00a401d8(p, &a); if (a != s->m_100) return 52000; if (n <= 3) return 52000; fn_00a402dc(p + 2, &l); if (s->m_104 != (int)l) return 52000; if (n <= 7) return 52000; fn_00a401d8(p + 6, &b); if (n <= 23) return 52000; fn_00a3cfac(s->m_108, p + 8); if (n <= 25) return 52000; fn_00a401d8(p + 24, &c); *s->m_4 = c; u32 r = stub_00a4ef04(s->m_120, 23, 0xffff, 0, 0, 192); if (r) return r; s->m_8 = 7; return r;'%v) for v in ('u16 b, a, c; u32 l;','u16 b; u16 a; u16 c; u32 l;')]
go('00a512e0','Sy* s, int, const u8* p, u32 n','P2SyiPKhj',O,'u32',700)

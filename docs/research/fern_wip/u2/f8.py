exec(open(__import__('os').environ['S']+'/u2/f0.py').read())
ML='extern "C" { void* fn_00bc8580(void*, const void*, u32); void* fn_00bc80a0(void*, int, u32); }\n'
O=[]
for ga,gi in (('[]','[0]'),('','')):
 for cs in ('0,136 1073741824,392 2147483648u,8 3221225472u,264','2147483648u,8 0,136 3221225472u,264 1073741824,392','0,136 2147483648u,8 1073741824,392 3221225472u,264'):
  sw=' '.join('case %s: p = g_014313c4_%s->m_%s; break;'%(x.split(',')[0],gi,x.split(',')[1]) for x in cs.split())
  for t in ('if (!p) return; if (s) fn_00bc8580(p, s, 128); else fn_00bc80a0(p, 0, 128);',):
   O.append(('struct Kg { int z[2]; char m_8[128]; char m_136[128]; char m_264[128]; char m_392[128]; }; extern "C" { extern Kg* g_014313c4_%s; }\n'%ga+ML,'char* p; switch (k & 0xc0000000) { %s default: return; } %s'%(sw,t)))
go('00a3f134','u32 k, const void* s','jPKv',O,'void')
O=[]
for t in ('u32','u8','int'):
 for l in ('const u8* p = (const u8*)&ip; for (int i = 0; i < 4; i++) { if (i) *s++ = 46; %s v = p[i]; %s t = v; if (v > 99) { *s++ = t / 100 + 48; t %%= 100; } if (v > 9) { *s++ = t / 10 + 48; t %%= 10; } *s++ = t + 48; } *s = 0;','const u8* p = (const u8*)&ip; for (int i = 0; i < 4; i++) { if (i) *s++ = 46; %s v = *p++; %s t = v; if (v > 99) { *s++ = t / 100 + 48; t %%= 100; } if (v > 9) { *s++ = t / 10 + 48; t %%= 10; } *s++ = t + 48; } *s = 0;','const u8* p = (const u8*)&ip; for (int i = 0; i < 4; i++) { %s v = p[i]; %s t = v; if (i > 0) *s++ = 46; if (v >= 100) { *s++ = 48 + t / 100; t %%= 100; } if (v >= 10) { *s++ = 48 + t / 10; t %%= 10; } *s++ = 48 + t; } *s = 0;'):
  for t2 in ('u32',):
   O.append(('','if (!s) return; '+l%(t,t2)))
go('00a3f318','char* s, u32 ip','Pcj',O,'void')
O=[]
for c in ('char','int'):
 for w in ('u32 ip = 0; if (s) { u8* p = (u8*)&ip; int v = 0; for (;;) { %s c = *s++; if (c == 0) { SH break; } if (c == 46) { SH v = 0; } else if ((u8)(c - 48) <= 9) v = v * 10 + c - 48; } } return ip;','u32 ip = 0; if (s) { u8* p = (u8*)&ip; int v = 0; %s c; while ((c = *s++) != 0) { if (c == 46) { SH v = 0; } else if (c >= 48 && c <= 57) v = v * 10 + c - 48; } SH } return ip;','u32 ip = 0; if (!s) return ip; u8* p = (u8*)&ip; int v = 0; while (true) { %s c = *s++; if (c == 0) break; if (c == 46) { SH v = 0; } else if (c >= 48 && c <= 57) v = v * 10 + (c - 48); } SH return ip;'):
  for t in ('int v','u32 v','u8 v'): O.append(('',(w%c).replace('int v',t).replace('SH','p[0] = p[1]; p[1] = p[2]; p[2] = p[3]; p[3] = v;')))
go('00a3f21c','const char* s','PKc',O,'u32')
TH='struct Th { int z[4]; int* m_16; };\nextern "C" s64 fn_00a3fc2c(int**);\n'
O=[(SY+TH+'extern "C" int fn_00a3fc2d(int**);\n',b) for b in ('if (!t || !t->m_16) return 2; if ((int)sy1(101, *t->m_16)) return 900; if (fn_00a3fc2c(&t->m_16)) return 100; t->m_16 = 0; return 0;','u32 r = 2; if (t && t->m_16) { r = 900; if ((int)sy1(101, *t->m_16) == 0) { r = 100; if (fn_00a3fc2c(&t->m_16) == 0) { r = 0; t->m_16 = 0; } } } return r;')]
print(SY[:600]); go('00a40fa0','Th* t','P2Th',O,'u32')
O=[('struct Tv { %s m_0, m_4; }; extern "C" s64 fn_0105b0a8();\n'%t,b) for t in ('u32','int') for b in ('s64 n = fn_0105b0a8(); int d = (n - ((u64)t->m_0 * 1000000 + t->m_4)) / 1000; *o = d; if (d < 0) *o = 0; return 0;','s64 n = fn_0105b0a8(); *o = (n - ((s64)t->m_0 * 1000000 + t->m_4)) / 1000; if (*o < 0) *o = 0; return 0;','s64 n = fn_0105b0a8(); *o = (n - ((s64)t->m_0 * 1000000 + (s64)t->m_4)) / 1000LL; if (*o < 0) *o = 0; return 0;')]
go('00a4437c','const Tv* t, int* o','PK2TvPi',O,'int')
TB='struct En { u16 a, b; }; struct Tb { int m_0; u32 m_4; En* m_8; };\n'+stub('void','stub_00a4516c','Tb**')
for ct,cm in (('int','i'),('u32','j')):
 O=[(TB+stub('void','stub_00a44ec0','u32, Tb*'),b) for b in ('if (!t) stub_00a4516c(&t); if (c != 0xffff && t->m_0 && i < t->m_4 && t->m_8[i].a == c) { stub_00a44ec0(i, t); return 0; } return 2;','if (!t) stub_00a4516c(&t); u32 r = 2; if (c != 0xffff && t->m_0 != 0 && i < t->m_4 && t->m_8[i].a == c) { stub_00a44ec0(i, t); r = 0; } return r;')]
 go('00a45af8','u32 i, %s c, Tb* t'%ct,'j%sP2Tb'%cm,O,'u32')
O=[(TB,b) for b in ('*o = 0xffff; if (!t) stub_00a4516c(&t); if (t->m_0 && t->m_8 && i < t->m_4 && t->m_8[i].a != 0xffff) *o = t->m_8[i].a;','*o = 0xffff; if (!t) stub_00a4516c(&t); if (t->m_0 && t->m_8) { const En* e = &t->m_8[i]; if (i < t->m_4 && e->a != 0xffff) *o = e->a; }')]
go('00a45ce4','u32 i, u32* o, Tb* t','jPjP2Tb',O,'void')
O=[(TB+ML,b) for b in ('if (!t) stub_00a4516c(&t); if (*n < t->m_4) { fn_00bc8580(d, t->m_8, *n * 4); return 56002; } if (t->m_8) fn_00bc8580(d, t->m_8, t->m_4 * 4); *n = t->m_4; return 0;','if (!t) stub_00a4516c(&t); u32 r; if (*n < t->m_4) { fn_00bc8580(d, t->m_8, *n * 4); r = 56002; } else { if (t->m_8) fn_00bc8580(d, t->m_8, t->m_4 * 4); *n = t->m_4; r = 0; } return r;')]
go('00a45df0','void* d, u32* n, Tb* t','PvPjP2Tb',O,'u32')
CN='struct Vf { u32 (*m_0)(void*, int, u16, u8*, int, int); }; struct Cn { int z[2]; int m_8; int z1[13]; u8 m_64; char y1[43]; int m_108, m_112; int y2; void* m_120; int y3[5]; u32 (*m_144)(void*, int, %s, u8*, int, int); };\n'
for fr in ('Cn*',):
 O=[(CN%u+'extern "C" Cn* fn_00a4957c(void*);\n'+stub('u32','stub_00a4a400','')+stub('void','stub_00a4a448','')+stub('Cn*','stub_00a4957c','u32'),b) for u in ('u16','u32') for b in ('u32 r = stub_00a4a400(); if (r) return r; r = 2; if (!(m & 0xf0)) { Cn* c = stub_00a4957c(h); if (c) { u8 b = m; c->m_64 = m; r = c->m_144(c->m_120, 13, 0xffff, &b, 1, 64); } } stub_00a4a448(); return r;','u32 r = stub_00a4a400(); if (r) return r; Cn* c; if ((m & 0xf0) == 0 && (c = stub_00a4957c(h)) != 0) { u8 b; c->m_64 = m; b = m; r = c->m_144(c->m_120, 13, 0xffff, &b, 1, 64); } else r = 2; stub_00a4a448(); return r;')]
 go('00a4aed0','u32 h, u8 m','jh',O,'u32'); go('00a4aed0','u32 h, u32 m','jj',O,'u32')
 O=[(CN%'u16'+stub('u32','stub_00a4a400','')+stub('void','stub_00a4a448','')+stub('Cn*','stub_00a4957c','u32'),b) for b in ('u32 r = stub_00a4a400(); if (r) return r; r = 2; Cn* c = stub_00a4957c(h); if (c) { r = 52013; if (c->m_8 == 8) { o[0] = c->m_108; o[1] = c->m_112; r = 0; } } stub_00a4a448(); return r;','u32 e = stub_00a4a400(); if (e) return e; u32 r = 2; Cn* c = stub_00a4957c(h); if (c) { if (c->m_8 == 8) { r = 0; o[0] = c->m_108; o[1] = c->m_112; } else r = 52013; } stub_00a4a448(); return r;')]
 go('00a4b058','u32 h, int* o','jPi',O,'u32')

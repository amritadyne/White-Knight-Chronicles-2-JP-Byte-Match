exec(open(__import__('os').environ['S']+'/u2/f00.py').read())
P=[(8,0,4),(0,4,8),(4,0,8),(0,8,4),(8,4,0),(4,8,0)]
Z=lambda p:' '.join('g.m_%d = 0;'%k for k in p)
O=[(GT+gd+FP+v0('void','00a3def8')+v0('void','00a3df4c')+v0('void','00a3dd4c'),('if (g.m_628 > 0) { stub_00a3def8(); stub_00a3df4c(); if (--g.m_628 == 0) { g_0153165c_->m_4(); stub_00a3dd4c(); fn_00bc80a0(g.m_80, 0, 548); %s } }'%Z(p)).replace('g.','g_01533e90_.')) for gd in GD('Gt','g_01533e90_') for p in P]
go('00a3dfa0','','v',O,'void')
O=[(GT+gd+FP+'extern "C" void fn_00a440d0();\n'+v0('void','00a3dd4c'),('if (!G) return 5; if (g.m_628 == 0) { u32 r = G->m_0(); if (r) return r; fn_00a440d0(); stub_00a3dd4c(); fn_00bc80a0(g.m_80, 0, 548); %s } g.m_628++; return 0;'%Z(p)).replace('g.','g_01533e90_.').replace('G','g_0153165c_')) for gd in GD('Gt','g_01533e90_') for p in P]
go('00a3edc8','','v',O,'u32')
O=[(QQ+stub('int','stub_00a40024','void**, void*'),'if (!q || !b) return 2; q->m_0 = 0; q->m_4 = 0; q->m_8 = 0; q->m_12 = 0; q->m_16 = 0; q->m_20 = 0; q->m_24 = 0; if (stub_00a40024(&q->m_16, b)) return 100; if (!q->m_16) return 100; '+s+' return 0;') for s in ('q->m_8 = b; q->m_20 = n; q->m_0 = 0; q->m_4 = 0; q->m_12 = 0; q->m_24 = 0;','q->m_24 = 0; q->m_8 = b; q->m_20 = n; q->m_0 = 0; q->m_4 = 0; q->m_12 = 0;')]
go('00a3c840','Qq* q, void* b, int n','P2QqPvi',O,'u32')
for ty,m in (('u32*','Pj'),('void**','PPv'),('Bx*','P2Bx'),('volatile int*','PVi'),('float*','Pf'),('u64*','Py')):
 z='o->a' if 'Bx' in ty else '*o'
 X=DV+'struct Bx { int a; };\n'
 go('00a3cc9c','Dv* d, %s o'%ty,'P2Dv'+m,[(X+FT(48,'int, '+ty)+IN+stub('u32','stub_00a3ca70','Dv*, int*'),q.replace('*o',z)) for q in ('*o = 0; if (!stub_00a3ca28(d)) return 2; if (!d->m_32 && !d->m_12) { int n = 0; u32 r = stub_00a3ca70(d, &n); if (r) return r; if (!n) { *o = 0; return 0; } d->m_32 = 1; } return g_0153165c_->m_f(d->m_8, o);',)],'u32')
for ra,rb in (('int','void'),('void','int')):
 for t,m in (('u32 a, u32 b','jj'),):
  O=[('struct Ft { int z[15]; %s (*m_60)(u32, u32); int y[9]; %s (*m_100)(u32, u32); }; '%(ra,rb)+gd,b) for gd in GD('Ft*','g_01531668_','{(Ft*)1}') for b in ('if (g_01531668_) { if (c) g_01531668_->m_60(a, b); else g_01531668_->m_100(a, b); }',)]
  go('00a2fed8',t+', int c',m+'i',O,'void')
TH='struct Th { int z[4]; u32* m_16; };\nextern "C" s64 fn_00a3fc2c(u32**);\n'
O=[(SY+TH,b) for b in ('if (!t || !t->m_16) return 2; if ((int)sy1(101, *t->m_16)) return 900; if (fn_00a3fc2c(&t->m_16)) return 100; t->m_16 = 0; return 0;','if (!t) return 2; u32* k = t->m_16; if (!k) return 2; if ((int)sy1(101, *k)) return 900; s64 r = fn_00a3fc2c(&t->m_16); if (r) return 100; t->m_16 = (u32*)(u32)r; return 0;','u32 r = 2; if (t && t->m_16) { r = 900; if ((int)sy1(101, *t->m_16) == 0) { r = 100; if (fn_00a3fc2c(&t->m_16) == 0) { r = 0; t->m_16 = 0; } } } return r;')]
go('00a40fa0','Th* t','P2Th',O,'u32')
H=stub('u32','stub_00a4a400','')+stub('void','stub_00a4a448','')+stub('Cn*','stub_00a4957c','u32')
O=[(CN%u+H,b) for u in ('u16','u32') for b in ('u32 e = stub_00a4a400(); if (e) return e; u32 r = 2; if (!(m & 0xf0)) { Cn* c = stub_00a4957c(h); if (c) { u8 b = m; c->m_64 = m; r = c->m_144(c->m_120, 13, 0xffff, &b, 1, 64); } } stub_00a4a448(); return r;','u32 e = stub_00a4a400(); if (e) return e; u32 r = 2; if (!(m & 0xf0)) { Cn* c = stub_00a4957c(h); if (c) { u8 b; c->m_64 = m; b = m; r = c->m_144(c->m_120, 13, 0xffff, &b, 1, 64); } } stub_00a4a448(); return r;')]
go('00a4aed0','u32 h, u8 m','jh',O,'u32'); go('00a4aed0','u32 h, u32 m','jj',O,'u32')
O=[(h+GT.replace('u64, int',a+', int')+gd+stub('u32','stub_00a3d134','void*, int*, %s*, int*'%a),b.replace('g.','g_01533e90_.').replace('u64 v',a+' v')) for gd in GD('Gt','g_01533e90_') for a,h in (('u64',''),('Pp',PR_)) for b in ('u32 r = 5; if (g.m_0) { int c = 0, n = 0; u64 v; do { r = stub_00a3d134(g.m_4, &n, &v, &c); if (r || !n) break; if (g.m_8) g.m_8(v, c); } while (n); } return r;','u32 r = 5; if (g.m_0) { int c, n; c = 0; n = 0; u64 v; do { r = stub_00a3d134(g.m_4, &n, &v, &c); if (r || !n) return r; if (g.m_8) g.m_8(v, c); } while (n); } return r;','if (!g.m_0) return 5; int c = 0, n = 0; u64 v; u32 r; do { r = stub_00a3d134(g.m_4, &n, &v, &c); if (r || !n) return r; if (g.m_8) g.m_8(v, c); } while (n); return r;','if (!g.m_0) return 5; int c = 0, n = 0; u64 v; u32 r; do { r = stub_00a3d134(g.m_4, &n, &v, &c); if (r) return r; if (!n) return r; if (g.m_8) g.m_8(v, c); } while (n); return r;')]
go('00a3d21c','','v',O,'u32')
O=[]
for a in ('u8 v = p[i]; u32 t = v;','u32 v = p[i]; u32 t = v;','u8 v = *p++; u32 t = v;','u8 t = p[i]; u8 v = t;'):
 for l in ('for (int i = 0; i < 4; i++) { if (i) *s++ = 46; A if (v > 99) { *s++ = t / 100 + 48; t %= 100; } if (v > 9) { *s++ = t / 10 + 48; t %= 10; } *s++ = t + 48; } *s = 0;','for (int i = 0; i < 4; i++) { if (i != 0) *s++ = 46; A if (v > 99) { u32 q = t / 100; *s++ = q + 48; t -= q * 100; } if (v > 9) { u32 q = t / 10; *s++ = q + 48; t -= q * 10; } *s++ = t + 48; } *s = 0;','for (int i = 0; i < 4; i++) { if (i) *s++ = 46; A if (v > 99) { *s++ = t / 100 + 48; t %= 100; *s++ = t / 10 + 48; t %= 10; } else if (v > 9) { *s++ = t / 10 + 48; t %= 10; } *s++ = t + 48; } *s = 0;'):
  O.append(('','if (!s) return; const u8* p = (const u8*)&ip; '+l.replace('A',a)))
go('00a3f318','char* s, u32 ip','Pcj',O,'void',)
O=[]
for h in ('','static inline void sh(u8* p, int v) { p[0] = p[1]; p[1] = p[2]; p[2] = p[3]; p[3] = v; }\n'):
 S_='sh(p, v);' if h else 'p[0] = p[1]; p[1] = p[2]; p[2] = p[3]; p[3] = v;'
 for d in ('(u8)(c - 48) <= 9','c >= 48 && c <= 57'):
  for l in ('for (; *s; s++) { char c = *s; if (c == 46) { S v = 0; } else if (D) v = v * 10 + c - 48; } S','char c; while ((c = *s++)) { if (c == 46) { S v = 0; continue; } if (D) v = v * 10 + c - 48; } S','for (;;) { char c = *s++; if (!c) break; if (c == 46) { S v = 0; continue; } if (D) { v = v * 10 + c - 48; } } S','for (;;) { char c = *s++; if (!c) { S break; } if (c == 46) { S v = 0; } else if (D) { v *= 10; v += c - 48; } }'):
   for q in ('u32 ip = 0; if (s) { u8* p = (u8*)&ip; int v = 0; L } return ip;','u32 ip = 0; u8* p = (u8*)&ip; if (s) { int v = 0; L } return ip;'):
    O.append((h,q.replace('L',l).replace('S',S_).replace('D',d)))
go('00a3f21c','const char* s','PKc',O,'u32')

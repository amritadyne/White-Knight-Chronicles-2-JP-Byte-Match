import os,re,itertools
exec(open(os.environ['S']+'/u2/i.py').read().split('# record writers')[0])
H='''struct P { u32 m_0; u32 z[2]; u32 m_12, m_16, m_20; u32 y[11]; u32 m_68, m_72; u32 x[4]; u32 m_92; };
struct T1 { u32 a; void (*m_4)(void*, u32); u32 b[5]; u32 (*m_28)(u32); }; struct T2 { u32 a[10]; void* (*m_40)(u32); };
extern const T1 g_013544c4_; extern const T2 g_01354468_;
struct S1 { void* a; u16 m_4; u32 m_8; u8 m_12; }; struct S2 { void* a; u32 m_4, m_8, m_12; u16 m_16; u8 m_18; };
struct V { float v[4]; void operator=(const V& o) { v[0] = o.v[0]; v[1] = o.v[1]; v[2] = o.v[2]; v[3] = o.v[3]; } };
struct Sn { char z[112]; int m_112; }; struct Q { char z0[24]; const char* m_24; char z1[92]; char m_120[4]; };
struct Gc { u32 z[2]; int m_8; u32 z2[13]; int m_64, m_68; }; extern Gc g_01538a80_;
struct Pr { u32 a, b; }; struct S3 { char n[256]; Pr p; void (*cb)(); }; extern int g_0141abd0_; struct Gm { char z[1408]; char m_1408[256]; }; Gm g_01531688_;
extern "C" { int fn_00a5dabc(void*, S1*); int fn_00a5dc98(void*, S2*); int fn_00a5c228(P*, void*, int, int); void fn_00a81860(void*, V*, V*, V*); void fn_00a96130(void*); int fn_00a93740(Sn**); int fn_00a9614c(void*, Sn*, const char*);
u32 fn_00a3cf5c(Pr*, u32, u32*); u32 fn_00a2e6f8(u32); void* fn_00bc8580(void*, const void*, u32); void* fn_00bc80a0(void*, int, u32); void* fn_00bc8af0(void*, const void*, u32); u32 fn_00a3e2c0(S3*); void fn_00a3232c(); }
'''
def E(a,sig,m,bodies,rt='void'): go(a,[H+rt+' f(%s) { %s }\n// as ._Z1f%s %s\n'%(sig,b,m,a) for b in bodies])
g='g_013544c4_'
A=lambda n:'void* b = __builtin_alloca(%s.m_28(%d)); %s.m_4(b, %s.m_28(%d)); '%(g,n,g,g,n)
O=[]
for dc,u in itertools.product(['int r;'],['s.m_4 = p->m_0; s.m_8 = p->m_12; s.m_12 = c; ','s.m_12 = c; s.m_4 = p->m_0; s.m_8 = p->m_12; ']):
  for t in ['s.a = g_01354468_.m_40(p->m_68); if (s.a == 0) return -21; ','void* k = g_01354468_.m_40(p->m_68); if (k == 0) return -21; s.a = k; ','u64 k = (u32)g_01354468_.m_40(p->m_68); if (k == 0) return -21; s.a = (void*)(u32)k; ','void* k = g_01354468_.m_40(p->m_68); int e = -21; if (k == 0) return e; s.a = k; ']:
    O.append('S1 s; if (p->m_92 == 0) return -11; '+A(16)+u+t+'int r = fn_00a5dabc(b, &s); if (r != 0) return r; return fn_00a5c228(p, b, 4, 33);')
    O.append('S1 s; if (p->m_92 == 0) return -11; '+A(16)+u+t+'int r = fn_00a5dabc(b, &s); if (r == 0) r = fn_00a5c228(p, b, 4, 33); return r;')
E('00a5caa8','P* p, u8 c','P1Ph',O,'int')
O=[]
for q in itertools.permutations(['s.m_16 = p->m_0; ','s.m_12 = p->m_20; ','s.m_18 = p->m_72 >> 28; ']):
  for t in ['s.m_8 = p->m_16; s.a = k; if (k == 0) return -21; s.m_4 = p->m_12; ','s.a = k; s.m_8 = p->m_16; if (k == 0) return -21; s.m_4 = p->m_12; ']:
    O.append('S2 s; '+A(20)+''.join(q)+'void* k = g_01354468_.m_40(p->m_68); '+t+'int r = fn_00a5dc98(b, &s); if (r != 0) return r; return fn_00a5c228(p, b, 4, 32);')
E('00a5c38c','P* p','P1P',O,'int')
O=[];O1=[]
for i,dl in itertools.product(['for (u32 i = 0; i < n; i++) b[i] = p[i]; '],['for (u32 m = N; m; m--) for (u32 i = 0; i < m; i++) fn_00a81860(t, &b[i], &b[i + 1], &b[i]); ','for (u32 m = N; m != 0; m--) { V* q = b; for (u32 i = 0; i < m; i++, q++) fn_00a81860(t, q, q + 1, q); } ']):
    O.append('V* b = (V*)__builtin_alloca(n * 16); '+i+dl.replace('N','n - 1')+'*o = b[0];')
    O1.append('u32 z = n * 16; V* b = (V*)__builtin_alloca(z + 16); '+i+'*(V*)((char*)b + z) = p[0]; '+dl.replace('N','n')+'*o = b[0];')
    O1.append('V* b = (V*)__builtin_alloca(n * 16 + 16); u32 i; for (i = 0; i < n; i++) b[i] = p[i]; b[i] = p[0]; '+dl.replace('N','n').replace('u32 i = 0','i = 0')+'*o = b[0];')
    O1.append('V* b = (V*)__builtin_alloca(n * 16 + 16); '+i+'b[n] = p[0]; '+dl.replace('N','n')+'*o = b[0];')
    O1.append('V* b = (V*)__builtin_alloca((n + 1) * 16); '+i+'b[n] = p[0]; '+dl.replace('N','n')+'*o = b[0];')
E('00a81b10','void* t, V* p, u32 n, V* o','PvP1VjS1_',O); E('00a81994','void* t, V* p, u32 n, V* o','PvP1VjS1_',O1)
O=[]
H=H.replace('extern Gc g','Gc g')
AL='Sn** b = (Sn**)__builtin_alloca(g->m_8 * 4); int n = fn_00a93740(b); '
for hd in ['Gc* g = &g_01538a80_; ']:
  for pre in ['fn_00a96130(p->m_120); if (p->m_24 && p->m_24[0]) { BB }']:
    for lp in ['for (int i = 0; i < n; i++) { Sn* s = b[i]; ','int i = 0; while (i < n) { Sn* s = *b; i++; b++; ','int i = 0; if (n > 0) do { Sn* s = b[i++]; ','for (int i = 0; i < n; ) { Sn* s = b[i++]; ']:
      for m in ['if (s->m_112) g->m_64 += fn_00a9614c(p->m_120, s, p->m_24);','if (s->m_112 == 0) continue; g->m_64 += fn_00a9614c(p->m_120, s, p->m_24);','if (s->m_112) { int w = g->m_64; w += fn_00a9614c(p->m_120, s, p->m_24); g->m_64 = w; }']:
        O.append(hd+pre.replace('BB',AL+lp+m+(' } while (i < n);' if ' do {' in lp else ' }')))
E('00a96398','Q* p','P1Q',O)
O=[]
for c in ['if (c == 0 || n >= c) return 3500; ','if (c != 0 && n < c) { BB } return 3500;']:
  bb='S3 s; fn_00bc80a0(&s, 0, 268); fn_00bc8af0(&s, g_01531688_.m_1408, 256); CB r = fn_00a3e2c0(&s); if (r == 0) g_0141abd0_ = n; return fn_00a2e6f8(r);'
  for ini in ['u32 c = 0; g_0141abd0_ = -1; ','g_0141abd0_ = -1; u32 c = 0; ']:
    O.append(ini+'Pr* b = (Pr*)__builtin_alloca((n + 1) * 8); u32 r = fn_00a2e6f8(fn_00a3cf5c(b, n + 1, &c)); if (r != 0) return r; '+(c.replace('BB',bb) if 'BB' in c else c+bb))
    O.append(ini+'Pr* b = (Pr*)__builtin_alloca((n + 1) * 8); u32 r = fn_00a2e6f8(fn_00a3cf5c(b, n + 1, &c)); if (r == 0) { r = 3500; if (c != 0 && n < c) { '+bb.replace('return fn_00a2e6f8(r);','r = fn_00a2e6f8(r);')+' } } return r;')
O=[o.replace('CB',c) for o in O for c in ['s.cb = fn_00a3232c; s.p = b[n];','s.p = b[n]; s.cb = fn_00a3232c;','Pr* q = &b[n]; Pr* d = &s.p; d->a = q->a; d->b = q->b; s.cb = fn_00a3232c;','Pr* q = &b[n]; Pr* d = &s.p; d->a = q->a; s.cb = fn_00a3232c; d->b = q->b;','fn_00bc8580(&s.p, &b[n], 8); s.cb = fn_00a3232c;','__builtin_memcpy(&s.p, &b[n], 8); s.cb = fn_00a3232c;']]
E('00a31fb8','u32 n','j',O,'u32')

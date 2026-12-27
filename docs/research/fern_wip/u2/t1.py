exec(open(__import__('os').environ['S']+'/u2/base6.py').read())
H=E0+LE+'struct Wv { char z[56]; }; struct Rh { u32 a; int m_4; Wv w[1]; }; struct Rr { char z[36]; char* m_36; int y[2]; int m_48; char x[88]; int m_140; }; struct Gw { char z[16]; u32 m_16; }; extern Gw g_0141b654_;\n'+stub('Rr*','stub_00a93b0c','int, const char*')
O=[]
for A,B in (('Wv*','(Wv*)'),('u32','(u32)'),):
  O+=['Rr* s = stub_00a93b0c(id, "FindWave"); T r = 0; if (s) { u32 n = k + 1000; if (o) *o = &s->m_140; if (n <= 64) { g_0141b654_.m_16 = le(n); r = C&g_0141b654_; } else if (s->m_36 && k >= 0 && k <= s->m_48 - 1) r = C((Wv*)(s->m_36 + 8) + k); } return (Wv*)r;'.replace('T',A).replace('C',B)]
O+=['Rr* s = stub_00a93b0c(id, "FindWave"); if (!s) return 0; u32 n = k + 1000; if (o) *o = &s->m_140; if (n <= 64) { g_0141b654_.m_16 = le(n); return (Wv*)&g_0141b654_; } if (!s->m_36 || k < 0 || k > s->m_48 - 1) return 0; return (Wv*)(s->m_36 + 8) + k;','Rr* s = stub_00a93b0c(id, "FindWave"); if (!s) return 0; if (o) *o = &s->m_140; if ((u32)(k + 1000) <= 64) { g_0141b654_.m_16 = le(k + 1000); return (Wv*)&g_0141b654_; } if (s->m_36 && k >= 0 && k <= s->m_48 - 1) return (Wv*)(s->m_36 + 8) + k; return 0;']
E('00a95398','int id, int k, int** o','iiPPi',O,'Wv*')
H='typedef long long s64;\n'+E0+'extern "C" int fn_00a952ac(s64, s64, int*);\n'+stub('int','stub_00aa150c','int, s64, s64, int, int, int')
E('00aa208c','s64 a, s64 b, int c, int d','xxii',['int n; if (fn_00a952ac(a, b, &n) && n > 0) return stub_00aa150c(1, a, b, c, d, 0); %s return -2;'%LOG('sgxsnd.c',1137,'unknown note (%d,%d,%d)\\n','a','b','c'),'int n; if (!fn_00a952ac(a, b, &n) || n <= 0) { %s return -2; } return stub_00aa150c(1, a, b, c, d, 0);'%LOG('sgxsnd.c',1137,'unknown note (%d,%d,%d)\\n','a','b','c')],'int')
H=VA+stub('int','stub_00a9fc54','char*, int, float')+stub('int','stub_00a9c3ac','int')
FM='va_list v; __builtin_va_start(v, L); char b[1024]; vsprintf(b, s, v); '
E('00a9fd40','const char* s, float a, float c, ...','PKcffz',[FM.replace('L','c')+q for q in ('return stub_00a9fc54(b, a >= 1.0f ? 4096 : a < -1.0f ? -4096 : (int)(a * 4096.0f), c);','int q; if (a >= 1.0f) q = 4096; else if (a < -1.0f) q = -4096; else q = (int)(a * 4096.0f); return stub_00a9fc54(b, q, c);','int q = 4096; if (!(a >= 1.0f)) { q = -4096; if (!(a < -1.0f)) q = (int)(a * 4096.0f); } return stub_00a9fc54(b, q, c);')],'int')
E('00a9fdf8','const char* s, int a, float c, ...','PKcifz',[FM.replace('L','c')+q for q in ('int q = -128; if (a > -129) { q = a; if (a > 128) q = 128; } return stub_00a9fc54(b, stub_00a9c3ac(q), c);','return stub_00a9fc54(b, stub_00a9c3ac(a < -128 ? -128 : a > 128 ? 128 : a), c);','int q = -128; if (a > -129) { q = a; if (a > 128) q = 128; } int r = stub_00a9c3ac(q); return stub_00a9fc54(b, r, c);')],'int')
H='typedef unsigned long size_t;\nstruct Nd { Nd* m_0; Nd* m_4; int m_8; int m_12; }; struct Rs { char z[424]; }; struct Gr { int m_0; Rs* m_4; int m_8; Nd m_12; Nd m_28; int y[8]; }; extern Gr g_01538a80_; extern "C" { void* memset(void*, int, size_t); void* fn_00aa6780(int, int); int fn_00aa5bb0(const char*, const char*, int*, int); void fn_00aa4abc(Nd*, void*, int, int); }\n'
O=[]
for i in ('N.m_0 = &N; N.m_4 = &N; N.m_12 = 0; N.m_8 = -1;','N.m_4 = &N; N.m_0 = &N; N.m_8 = -1; N.m_12 = 0;','N.m_0 = N.m_4 = &N; N.m_8 = -1; N.m_12 = 0;'):
  for q in ('if (g_01538a80_.m_4) { %s %s fn_00aa4abc(&g_01538a80_.m_28, g_01538a80_.m_4, g_01538a80_.m_8, 424); g_01538a80_.m_0 = 1; return 1; } return 0;','if (!g_01538a80_.m_4) return 0; %s %s fn_00aa4abc(&g_01538a80_.m_28, g_01538a80_.m_4, g_01538a80_.m_8, 424); g_01538a80_.m_0 = 1; return 1;'):
    O.append('memset(&g_01538a80_, 0, 76); fn_00aa5bb0(c, "sgx-res-nslot", &g_01538a80_.m_8, 64); g_01538a80_.m_4 = (Rs*)fn_00aa6780(g_01538a80_.m_8 * 424, 1); '+q%(i.replace('N','g_01538a80_.m_12'),i.replace('N','g_01538a80_.m_28')))
E('00a97090','const char* c','PKc',O,'int')
H='struct Cq { int op, a, b; }; struct Vc { char z[17]; signed char m_17; char y[72]; short m_90; short w; short m_94; int m_96; char x[152]; %s char u[%d]; short m_348; short v; %s m_352; };\n'
H0=H
for d,n in (('struct { Cq q[8]; } m_252;',0),):
  H=H0%('Cq m_252[8];',0,'unsigned short')
  H=H.replace('char u[0];','')
  T='if (%s) { Cq* c = &v->m_252[v->m_348]; v->m_352++; v->m_348++; c->op = op; c->a = a; c->b = b; return 1; } return 0;'%'a < b'
  O=[]
  for x in ('if (op != 3) { if (v->m_17 > 2) { a += 637; b += 637; } else { a += 256; b += 256; } } ','if (op != 3) { int d = v->m_17 > 2 ? 637 : 256; a += d; b += d; } '):
    for y in ('if (a < 0) a = 0; if (b < 0) b = 0; ',):
      for w in ('if (v->m_96 > 0) { int n = v->m_96 / v->m_90 * v->m_94; if (a > n) a = n; if (b > n) b = n; } ',):
        O+=[x+y+w+T,x+y+w+T.replace('Cq* c = &v->m_252[v->m_348]; v->m_352++; v->m_348++;','Cq* c = &v->m_252[v->m_348++]; v->m_352++;'),x+y+w+T.replace('Cq* c = &v->m_252[v->m_348]; v->m_352++; v->m_348++;','v->m_352++; Cq* c = &v->m_252[v->m_348++];')]
  E('00a8833c','Vc* v, int op, int a, int b','P2Vciii',O,'int')
H='struct Va { char z[16]; u8 m_16; char y[55]; }; struct Vb { char z[16]; u8 m_16; char y[343]; }; struct Vs { char z[4]; u8 m_4; char y[51]; signed char m_56; u8 m_57; short m_58; char x[12]; }; struct Gv { char z[8]; Vs* m_8; char y[52]; int m_64; char x[224]; Va* m_292; char w[40]; Vb* m_336; }; extern Gv g_01534ce0_;\n'
E('00a88434','int id','i',['Vs* s = &g_01534ce0_.m_8[id]; if (s->m_58 >= 0) { if (!s->m_57) { switch (s->m_56) { case 0: g_01534ce0_.m_292[s->m_58].m_16 = g_01534ce0_.m_64 + 2; break; case 1: g_01534ce0_.m_336[s->m_58].m_16 = g_01534ce0_.m_64 + 2; break; } } s->m_56 = -1; s->m_58 = -1; s->m_57 = 0; } s->m_4 &= ~1;','Vs* s = &g_01534ce0_.m_8[id]; int n = s->m_58; if (n >= 0) { if (!s->m_57) { if (s->m_56 == 0) g_01534ce0_.m_292[n].m_16 = g_01534ce0_.m_64 + 2; else if (s->m_56 == 1) g_01534ce0_.m_336[n].m_16 = g_01534ce0_.m_64 + 2; } s->m_56 = -1; s->m_57 = 0; s->m_58 = -1; } s->m_4 &= ~1;'])
H='struct Cb { int a, m_4, m_8; }; struct Bk { int a, b; Cb* m_8[2]; }; struct Gv { char z[48]; Bk m_48; int m_64; }; extern Gv g_01534ce0_; extern "C" { int fn_00a88514(Cb*, int, int, int); }\n'+stub('void','stub_00a89420','')
E('00a89528','int a, int b, int n','iii',['Cb* c = g_01534ce0_.m_48.m_8[g_01534ce0_.m_64]; if (c->m_4 <= n + (c->m_8 + 8)) stub_00a89420(); return fn_00a88514(g_01534ce0_.m_48.m_8[g_01534ce0_.m_64], a, b, n);'],'int')
H=E0+'typedef long long s64; struct Gv { char z[284]; int m_284; char y[8436]; void* m_8724; int m_8728; float m_8732; }; extern Gv g_01534ce0_; extern "C" { s64 fn_00a9013c(); double fn_00a93508(s64, s64); float fn_00a93508_(s64, s64); void fn_00aa5484(float); void fn_00a935d8(float); int fn_00aa4c58(int); void* fn_00a90e24(const char*, int (*)(void*), int, int, int); }\n'
H=H.replace('double fn_00a93508(s64, s64); float fn_00a93508_(s64, s64);','float fn_00a93508(s64, s64);')
E('00a89738','void*','Pv',['s64 t = fn_00a9013c(); while (!g_01534ce0_.m_8728) { s64 n = fn_00a9013c(); float d = fn_00a93508(n, t); t = n; fn_00aa5484(d); fn_00a935d8(g_01534ce0_.m_8732); } return 0;'],'int')
H+='extern "C" int fn_00a89738(void*);\n'+stub('void','stub_00a895cc','float')
E('00a89628','float t, int a, int n','fii',['stub_00a895cc(t); g_01534ce0_.m_8732 = t; g_01534ce0_.m_8728 = 0; if (n <= 0) n = g_01534ce0_.m_284; g_01534ce0_.m_8724 = fn_00a90e24("sgx-async-tick", fn_00a89738, 0, a, n); if (!g_01534ce0_.m_8724) { %s return 0; } fn_00aa4c58(1); return 1;'%LOG('sgxps3.c',4712,'failed to create async tick thread\\n')],'int')
H='struct Nd { Nd* m_0; Nd* m_4; int m_8; int m_12; };\n'
O=[]
for i in ('p->m_0 = p; p->m_4 = p; p->m_12 = 0; p->m_8 = i;','p->m_4 = p; p->m_0 = p; p->m_8 = i; p->m_12 = 0;','p->m_0 = p->m_4 = p; p->m_8 = i; p->m_12 = 0;'):
  for q in ('p->m_0 = h; p->m_4 = h->m_4; p->m_0->m_4 = p; p->m_4->m_0 = p;','p->m_4 = h->m_4; p->m_0 = h; h->m_4 = p; p->m_4->m_0 = p;','p->m_4 = h->m_4; h->m_4 = p; p->m_0 = h; p->m_4->m_0 = p;'):
    O+=['for (int i = 0; i < n; i++) { Nd* p = (Nd*)a; %s %s a += z; }'%(i,q),]
E('00aa4abc','Nd* h, char* a, int n, int z','P2NdPcii',O)
E('00aa4b14','Nd* h, int* o','P2NdPi',['int n = 0; for (Nd* s = h->m_4; s->m_8 >= 0; s = s->m_4) { if (o) *o = s->m_8; o++; n++; } return n;','int n = 0; for (Nd* s = h->m_4; s->m_8 >= 0; s = s->m_4) { if (o) o[n] = s->m_8; n++; } return n;'],'int')
H=''
E('00aa4a60','const char* s','PKc',["for (; *s; s++) if (*s == '*' || *s == '?') return 1; return 0;","for (; *s; s++) if (*s == '?' || *s == '*') return 1; return 0;","for (; *s; s++) switch (*s) { case '*': case '?': return 1; } return 0;"],'int')
H='struct Gd { int z[3]; int m_12; }; extern Gd g_01538dd0_;\n'
E('00aa4c58','u32 v','j',['int o = g_01538dd0_.m_12; if (v > 1) return -1; g_01538dd0_.m_12 = v; return o;','int o = g_01538dd0_.m_12; if (v <= 1) { g_01538dd0_.m_12 = v; return o; } return -1;'],'int')

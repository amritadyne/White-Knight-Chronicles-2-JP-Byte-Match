exec(open(__import__('os').environ['S']+'/u2/base6.py').read())
t=open(S+'/u2/t1.py').read(); T1x=t
def seg(a,b): return T1x[T1x.index(a):T1x.index(b)]
exec(seg("H=E0+LE+'struct Wv","O=[]\nfor A,B"))
GI='static inline %s gw(Rr* s, int k, int** o) { %s }\n'
O=[]
bod=['if (!s) return 0; u32 n = k + 1000; if (o) *o = &s->m_140; if (n <= 64) { g_0141b654_.m_16 = le(n); return &g_0141b654_; } if (!s->m_36 || k < 0 || k > s->m_48 - 1) return 0; return (Wv*)(s->m_36 + 8) + k;','if (s) { u32 n = k + 1000; if (o) *o = &s->m_140; if (n <= 64) { g_0141b654_.m_16 = le(n); return &g_0141b654_; } if (s->m_36 && k >= 0 && k <= s->m_48 - 1) return (Wv*)(s->m_36 + 8) + k; } return 0;']
H1=H
for b in bod:
  H=H1+GI%('void*',b)
  E('00a95398','int id, int k, int** o','iiPPi',['return (Wv*)gw(stub_00a93b0c(id, "FindWave"), k, o);','Rr* s = stub_00a93b0c(id, "FindWave"); return (Wv*)gw(s, k, o);'],'Wv*')
H=VA+stub('void','stub_00a9fc54','char*, int, float')+stub('int','stub_00a9c3ac','int')
FM='va_list v; __builtin_va_start(v, c); char b[1024]; vsprintf(b, s, v); '
E('00a9fd40','const char* s, float a, float c, ...','PKcffz',[FM+q for q in ('int q = 4096; if (a < 1.0f) { q = -4096; if (!(a < -1.0f)) q = (int)(a * 4096.0f); } stub_00a9fc54(b, q, c);','int q; if (!(a < 1.0f)) q = 4096; else if (a < -1.0f) q = -4096; else q = (int)(a * 4096.0f); stub_00a9fc54(b, q, c);')])
E('00a9fdf8','const char* s, int a, float c, ...','PKcifz',[FM+'int q = -128; if (a > -129) { q = a; if (a > 128) q = 128; } stub_00a9fc54(b, stub_00a9c3ac(q), c);'])
exec(seg("H='typedef unsigned long size_t;","O=[]\nfor i in ('N.m_0"))
O=[]
H0=H; TT='static inline void ini(Nd* s) { %s }\n'
for i in ('s->m_0 = s; s->m_4 = s; s->m_12 = 0; s->m_8 = -1;','s->m_4 = s; s->m_0 = s; s->m_8 = -1; s->m_12 = 0;','s->m_0 = s->m_4 = s; s->m_8 = -1; s->m_12 = 0;','s->m_0 = s->m_4 = s; s->m_12 = 0; s->m_8 = -1;'):
 for ex in (0,1):
  H=H0+TT%i
  if ex: H=H.replace('extern Gr g_','Gr g_')
  E('00a97090','const char* c','PKc',['memset(&g_01538a80_, 0, 76); fn_00aa5bb0(c, "sgx-res-nslot", &g_01538a80_.m_8, 64); g_01538a80_.m_4 = (Rs*)fn_00aa6780(g_01538a80_.m_8 * 424, 1); '+q for q in ('if (!g_01538a80_.m_4) return 0; ini(&g_01538a80_.m_12); ini(&g_01538a80_.m_28); fn_00aa4abc(&g_01538a80_.m_28, g_01538a80_.m_4, g_01538a80_.m_8, 424); g_01538a80_.m_0 = 1; return 1;','if (!g_01538a80_.m_4) return 0; ini(&g_01538a80_.m_28); ini(&g_01538a80_.m_12); fn_00aa4abc(&g_01538a80_.m_28, g_01538a80_.m_4, g_01538a80_.m_8, 424); g_01538a80_.m_0 = 1; return 1;')],'int')
exec(seg("H='struct Cb {","E('00a89528'")); H=H.replace('int fn_00a88514','void fn_00a88514')
E('00a89528','int a, int b, int n','iii',['Cb* c = g_01534ce0_.m_48.m_8[g_01534ce0_.m_64]; if (c->m_4 <= n + (c->m_8 + 8)) stub_00a89420(); fn_00a88514(g_01534ce0_.m_48.m_8[g_01534ce0_.m_64], a, b, n);'])
exec(seg("H=E0+'typedef long long s64; struct Gv { char z[284]","E('00a89738'"))
E('00a89738','void*','Pv',['s64 n = fn_00a9013c(); while (!g_01534ce0_.m_8728) { s64 t = n; n = fn_00a9013c(); fn_00aa5484(fn_00a93508(n, t)); fn_00a935d8(g_01534ce0_.m_8732); } return 0;','s64 t, n; t = fn_00a9013c(); while (!g_01534ce0_.m_8728) { n = fn_00a9013c(); fn_00aa5484(fn_00a93508(n, t)); t = n; fn_00a935d8(g_01534ce0_.m_8732); } return 0;','Gv* g = &g_01534ce0_; s64 t = fn_00a9013c(); while (!g->m_8728) { s64 n = fn_00a9013c(); fn_00aa5484(fn_00a93508(n, t)); t = n; fn_00a935d8(g->m_8732); } return 0;','Gv* g = &g_01534ce0_; s64 n = fn_00a9013c(); while (!g->m_8728) { s64 t = n; n = fn_00a9013c(); fn_00aa5484(fn_00a93508(n, t)); fn_00a935d8(g->m_8732); } return 0;'],'int')
H='struct Nd { Nd* m_0; Nd* m_4; int m_8; int m_12; };\nstatic inline Nd* nx(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) n = 0; return n; }\nstatic inline Nd* nz(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return n; }\ntemplate<class T> static inline T* nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return (T*)n; }\nstruct Dd : Nd { int z; };\n'
E('00aa4b14','Nd* h, int* o','P2NdPi',['int n = 0; for (%s* s = %s(h); s; s = %s(s)) { %s n++; } return n;'%(T,N,N,b) for T,N in (('Nd','nx'),('Nd','nz'),('Dd','nxt<Dd>')) for b in ('if (o) *o = s->m_8; o++;','if (o) o[n] = s->m_8;')],'int')
ORD="lwz"
H=(BQ%'').replace('Gq g_01538acc_;','')
i=H.index('extern "C" { void fn_00a7a920'); H=H[:i]+'struct Pq { char z[96]; }; struct Pt : Nd { int m_16, m_20; Nd m_24; Nd m_40; Pq m_56; char y[8]; int m_160, m_164; s64 m_168; float m_176, m_180, m_184; }; struct Gp { int z0; Nd m_4; Nd m_20; char z36[56]; Pq m_92; }; Gp g_01534c14_; extern "C" void* memcpy(void*, const void*, unsigned long);\n'
O=[]
B='Nd* s0 = g_01534c14_.m_20.m_4; Pt* s; if (s0->m_8 >= 0) s = (Pt*)s0; else s = 0; if (!s) { %s return -1; } '%LG2('sgxport.c',608,'empty port slot\\n')
for i in ('ini(&s->m_24); ini(&s->m_40); s->m_12 = 1; s->m_16 = x; s->m_20 = k;','s->m_12 = 1; s->m_16 = x; s->m_20 = k; ini(&s->m_24); ini(&s->m_40);'):
  for m in ('s->m_56 = g_01534c14_.m_92;','memcpy(&s->m_56, &g_01534c14_.m_92, 96);'):
    for z in ('s->m_160 = 0; s->m_164 = -1; s->m_168 = 0; s->m_184 = 0; s->m_176 = 0; s->m_180 = 0;','s->m_160 = 0; s->m_164 = -1; s->m_168 = 0; s->m_176 = 0; s->m_180 = 0; s->m_184 = 0;'):
      O.append(H+UL+INS+'int f(int k, int x) { '+B+i+' if (k == 1) '+m+' '+z+' unl(s); ins(s, &g_01534c14_.m_4); return s->m_8; }\n// as ._Z1fii 00a86f7c\n')
go('00a86f7c',O)
H=ND4+'template<class T> static inline T* nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return (T*)n; }\nstruct Vn : Nd { char z[38]; signed char m_54; char y; short m_56[8]; }; struct Sn2 { char z[18]; short m_18; }; struct Pt { char z[16]; Sn2* m_16; int y; Nd m_24; }; struct Mg { int a, m_4, m_8; }; extern "C" { int fn_00a94c78(int); u32 fn_00a950f4(int, int); void fn_00a94c20(int); void fn_00a8e368(int, int, int, int); }\n'
H='typedef unsigned int u32;\n'+H.replace('typedef unsigned int u32;','')
E('00a8655c','Pt* p, Mg* q','P2PtP2Mg',['int h = p->m_16->m_18; int a = q->m_4; int b = q->m_8; if (!fn_00a94c78(h)) return; u32 v = fn_00a950f4(p->m_16->m_18, b); for (Vn* s = nxt<Vn>(&p->m_24); s; s = nxt<Vn>(s)) { if (s->m_8 == a) { for (int i = 0; i < s->m_54; i++) if (s->m_56[i] >= 0) fn_00a8e368(s->m_56[i], 7, v >> 16, v & 0xffff); } } fn_00a94c20(h);','int h = p->m_16->m_18; int a = q->m_4; int b = q->m_8; if (!fn_00a94c78(h)) return; u32 v = fn_00a950f4(p->m_16->m_18, b); int hi = v >> 16, lo = v & 0xffff; for (Vn* s = nxt<Vn>(&p->m_24); s; s = nxt<Vn>(s)) { if (s->m_8 == a) { for (int i = 0; i < s->m_54; i++) { int c = s->m_56[i]; if (c >= 0) fn_00a8e368(c, 7, hi, lo); } } } fn_00a94c20(h);'])
H='typedef unsigned int u32; struct Pz { short a, m_2; int b[2]; %s m_12; int c[2]; %s m_24; int d[2]; int m_36; };\n'
H0=H
for ty in (('u32*','int*'),('int','int'),('u32','u32')):
  H=H0%ty+stub('void','stub_00a888d4','u32, int, int, int')+stub('void','stub_00a8889c','u32, int, int, int, int')
  E('00a88908','u32 v, Pz* p, int n','jP2Pzi',['u32* m = (u32*)p->m_12; int* w = (int*)p->m_24; if (p->m_36 > 3) { stub_00a8889c(v, n ? 8708 : 8711, (int)w, (int)m, p->m_2); } else { for (int i = 0; i < p->m_2; i++) if (m[i >> 5] & (1 << (i & 31))) stub_00a888d4(v, n ? 8706 : 8709, i, w[i]); }','u32* m = (u32*)p->m_12; int* w = (int*)p->m_24; if (p->m_36 <= 3) { int c = n ? 8706 : 8709; for (int i = 0; i < p->m_2; i++) if ((1 << (i & 31)) & m[i >> 5]) stub_00a888d4(v, c, i, w[i]); return; } stub_00a8889c(v, n ? 8708 : 8711, (int)w, (int)m, p->m_2);'])
H=E0+'struct Cb { int a, m_4, m_8; }; struct Bk { int a, b; Cb* m_8[2]; }; struct Gv { int z, m_4; char y[40]; Bk m_48; int m_64, m_68; }; extern Gv g_01534ce0_; extern "C" void fn_00a935d8(float);\n'
import subprocess
fmt=re.search(r'voice command[^"]*',subprocess.run(['python3',S+'/hd.py','00a89420'],capture_output=True,text=True).stdout).group(0).replace('\n','\\n')
L=LG2('sgxps3.c',4273,fmt,'g_01534ce0_.m_4','g_01534ce0_.m_68','g_01534ce0_.m_64')
E('00a89420','','v',['while (g_01534ce0_.m_68 >= 0) { %s fn_00a935d8(0.0001f); } g_01534ce0_.m_68 = g_01534ce0_.m_64; g_01534ce0_.m_64 = %s; g_01534ce0_.m_48.m_8[g_01534ce0_.m_64]->m_8 = 0;'%(L,q) for q in ('g_01534ce0_.m_64 == 0','!g_01534ce0_.m_64','g_01534ce0_.m_64 ? 0 : 1')])
exec(seg("H='struct Cq { int op","E('00a8833c'"))
O2=O[4:5]; r,D=bat.score('00a8833c',[H+'int f(Vc* v, int op, int a, int b) { %s }\n// as ._Z1fP2Vciii 00a8833c\n'%O[4]]); print('833c',r); bat.show('00a8833c',D[0],1500)

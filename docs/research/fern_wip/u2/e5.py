import os,re,itertools
exec(open(os.environ['S']+'/u2/i.py').read().split('# record writers')[0])
H='''struct Op { void (*f)(void*, float); }; struct Vt { u32 z[3]; void (*m_12)(void*, float); };
struct Sn { char z0[8]; int m_8; int m_12; u8 m_16, m_17; short m_18; u32 z20; const char* m_24; u32 z28; short m_32; char z34[6]; short m_40; char z42[6]; float m_48, m_52; int z56; char m_60[52]; int m_112; char z116[96]; short m_212, m_214, m_216; char z218[74]; char m_292; u8 m_293; char z294[2]; union { Vt* m_296; }; const char* m_300; char z304[81]; signed char m_385; short m_386; int m_388; float m_392; int z396[2]; float m_404; };
struct Ct { int a, b; };
struct Gl { u32 z[9]; int m_36; int m_40; u32 z2; Ct c[32]; u32 y[99]; int m_696; }; extern Gl g_01538b14_;
struct Gc { u32 z[2]; int m_8; u32 z2[8]; char m_44[20]; int m_64, m_68; }; Gc g_01538a80_;
extern int g_0141b690_[]; extern int g_0143156c_[];
extern "C" { void fn_00a92520(); void fn_00a91634(); int fn_00a9c1c4(Sn**); int fn_00a93740(Sn**); int fn_00a94ce8(int, void*, void*, void*, void*); int fn_00bc97a0(const void*, const void*); void fn_00a96130(void*); void fn_00a96398(Sn*); int fn_00a9614c(void*, Sn*, const char*); void fn_00a9db64(Sn*, int); int fn_00a93bb8(int, const char*); int fn_00aa5d44(int, const char*, int, const char*, ...); void fn_00aa032c(Sn*, int); }
'''
def E(a,sig,m,bodies,rt='void'): go(a,[H+rt+' f(%s) { %s }\n// as ._Z1f%s %s\n'%(sig,b,m,a) for b in bodies])
A='Sn** b = (Sn**)__builtin_alloca(g_01538a80_.m_8 * 4);'; A2='Sn** b = (Sn**)__builtin_alloca(g_01538b14_.m_40 * 4);'
L='fn_00a92520(); '+A+' int n = fn_00a93740(b); fn_00a91634(); '; L2='fn_00a92520(); '+A2+' int n = fn_00a9c1c4(b); fn_00a91634(); '
O=[]
for lp in ['for (int i = 0; i < n; i++) { Sn* s = b[i]; ','for (int i = 0; i < n; i++) { Sn* s = *b++; ']:
    O.append(lp)
E('00a95e00','void* a, int* o, void* c, void* d, void* e','PvPiS_S_S_',[L+l+'if (fn_00a94ce8(s->m_8, a, c, d, e)) { if (o) *o = s->m_8; return 1; } } return 0;' for l in O],'int')
E('00a95f74','const void* a','PKv',[L+l+'if (s->m_24 && fn_00bc97a0(s->m_24, a) == 0) return s->m_8; } return 0;' for l in O]+[L+l+'if (s->m_24 != 0) if (fn_00bc97a0(s->m_24, a) == 0) return s->m_8; } return 0;' for l in O],'int')
O3=[]
for l in O+['int i = 0; if (n > 0) do { Sn* s = *b; b++; i++; ','for (int i = 0; i < n; ) { Sn* s = b[i++]; ']:
  for m in ['if (s->m_112) g->m_68 += fn_00a9614c(g->m_44, s, "cat");','if (s->m_112) g->m_68 = g->m_68 + fn_00a9614c(g->m_44, s, "cat");','if (s->m_112) { int w = g->m_68; g->m_68 = w + fn_00a9614c(h, s, "cat"); }','if (s->m_112) { int w = fn_00a9614c(h, s, "cat"); g->m_68 += w; }','if (s->m_112) { int w = g->m_68; w += fn_00a9614c(h, s, "cat"); g->m_68 = w; }']:
    e='} while (i < n);' if ' do {' in l else '}'
    O3.append('Gc* g = &g_01538a80_; char* h = g->m_44; fn_00a96130(g->m_44); g->m_64 = 0; g->m_68 = 0; '+A.replace('g_01538a80_.','g->')+' int n = fn_00a93740(b); '+l+'fn_00a96398(s); '+m+' '+e)
E('00a964e4','','v',O3)
O2=[]
for c in ['int w = v < -4096 ? -4096 : v > 4096 ? 4096 : v;','int w = -4096; if (v > -4097) { w = v; if (v > 4096) w = 4096; }']:
  for pt in ['Ct* c = (Ct*)&g_01538b14_ + (k + 6);','int o = k * 8 + 48; Ct* c = (Ct*)((char*)&g_01538b14_ + o);','Ct* c = &g_01538b14_.c[k];']:
    for pre in ['if ((u32)k > 31) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "sgxsnd.c", 3261, "out of category range (%d)", k); return; } ']:
      O2.append(pre+c+' '+pt+' if (c->b != w) { c->b = w; '+L2+O[0]+'if (s->m_32 == k) fn_00a9db64(s, 1); } }')
      O2.append('if ((u32)k > 31) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "sgxsnd.c", 3261, "out of category range (%d)", k); } else { '+c+' '+pt+' if (c->b != w) { c->b = w; '+L2+O[0]+'if (s->m_32 == k) fn_00a9db64(s, 1); } } }')
H=H.replace('extern Gl g','Gl g')
E('00a9dde4','int k, int v','ii',O2)
E('00a9f28c','int k','i',[L2+l+'if (k != 0) { int t = s->m_18; if (t >= 0) { const char* p = s->m_300; if (p && *p) s->m_40 = fn_00a93bb8(t, p); } } fn_00a9db64(s, 1); }' for l in O])

O=[]
CM='s->m_404 = 0.0f; Tr* q = (Tr*)&s->m_212; q->c = 0; q->a = 0; q->b = 0; s->m_292 = 0;'
for l,cc,d in itertools.product(['for (int i = 0; i < n; i++) { Sn* s = b[i]; '],['if (c >= 0 && s->m_388 < ((Ca*)g_01538b14_.m_36)[c].m_388) s->m_392 += v;'],[
 'if (!(s->m_12 & 0x10) || (s->m_17 & 1)) { int t = s->m_385; if (t > 0 && s->m_52 <= s->m_48) { if (t != 1) goto z; s->m_385 = 2; } '+CM+' } else { z: fn_00aa032c(s, 0); }',
 'int k = 1; if (!(s->m_12 & 0x10) || (s->m_17 & 1)) { int t = s->m_385; if (t > 0 && s->m_52 <= s->m_48) { if (t == 1) s->m_385 = 2; else k = 0; } } else k = 0; if (k) { '+CM+' } else fn_00aa032c(s, 0);',
 'if (cu(s)) { '+CM+' } else fn_00aa032c(s, 0);']):
  for dc in [';','.']:
    O.append(L2+l+'if (s->m_293 & 1) { if (s->m_296->m_12) s->m_296->m_12(s, v); if (s->m_12 & 0x100) { s->m_392 = 0.0f; s->m_388++; } int c = s->m_386; '+cc+' '+d+' } }')
    if dc=='.': O[-1]=O[-1].replace('s->m_392 = 0.0f; s->m_388++;','s->m_388++; s->m_392 = 0.0f;')
H+='static inline int cu(Sn* s) { if ((s->m_12 & 0x10) && !(s->m_17 & 1)) return 0; int t = s->m_385; if (t > 0 && s->m_52 <= s->m_48) { if (t != 1) return 0; s->m_385 = 2; } return 1; }\n'
H=H.replace('struct Ct','struct Ca { u32 z[97]; int m_388; u32 y[46]; }; struct Tr { short a, b, c; };\nstruct Ct',1)
E('00aa0630','float v','f',O)

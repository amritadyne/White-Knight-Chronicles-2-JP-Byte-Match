import os,re,itertools
exec(open(os.environ['S']+'/u2/i.py').read().split('# record writers')[0])
H='''struct P { u32 z[4]; u32 m_16, m_20; u32 m_24, m_28; u32 y[6]; const void* m_56; u32 m_60; u8 m_64, m_65; u32 x[13]; void* m_120; };
struct R { char z[64]; u8 m_64; u32 m_68, m_72, m_76, m_80, m_84, m_88; };
extern int g_0141b690_[]; extern u32 g_0143156c_[];
extern "C" { void fn_00a40114(void*, u8); void fn_00a401b4(void*, u16); void fn_00a402a4(void*, u32); u32 fn_00a2e494(); u32 fn_00a52c10(void*, void*, u16, int); void* fn_00bc80a0(void*, int, u32); void* fn_00bc8580(void*, const void*, u32);
u32 fn_00a5e5f8(int); void fn_00a5ec70(R*, u32); int fn_00a5e79c(R*, P*); char* fn_00bcdd30(const char*, int); void* fn_00ac8bac(char*);
int fn_00a971cc(int, int, void*); int fn_00a7e87c(void*); int fn_00a7eab8(void*, void*, void*); int fn_00aa5d44(u32, const char*, int, const char*, ...); }
'''
def E(a,sig,m,bodies,rt='void'): go(a,[H+rt+' f(%s) { %s }\n// as ._Z1f%s %s\n'%(sig,b,m,a) for b in bodies])
al='__builtin_alloca'
E('00a53ea4','P* p','P1P',['char* b = (char*)%s(2); fn_00a40114(b, p->m_64); fn_00a40114(b + 1, p->m_65); return fn_00a52c10(p->m_120, b, 2, 33);'%al],'u32')
E('00a54084','P* p','P1P',['char* b = (char*)%s(1); fn_00a40114(b, 0); return fn_00a52c10(p->m_120, b, 1, 35);'%al],'u32')
E('00a54274','P* p','P1P',['char* b = (char*)%s(6); fn_00a401b4(b, 1); fn_00a401b4(b + 2, 112); fn_00a401b4(b + 4, 0); return fn_00a52c10(p->m_120, b, 6, 36);'%al],'u32')
O=[]
for n in ['u16 n','u32 n','int n']:
  for z in ['72 + p->m_60','p->m_60 + 72']:
    O.append('char* b = (char*)%s(%s); fn_00a402a4(b, p->m_28); fn_00a402a4(b + 4, fn_00a2e494()); fn_00bc80a0(b + 8, 0, 64); %s = 72; if (p->m_60) { fn_00bc8580(b + 72, p->m_56, p->m_60); n = %s; } return fn_00a52c10(p->m_120, b, n, 0);'%(al,z,n,z))
    O.append('char* b = (char*)%s(%s); fn_00a402a4(b, p->m_28); fn_00a402a4(b + 4, fn_00a2e494()); fn_00bc80a0(b + 8, 0, 64); %s = 72; if (p->m_60) { fn_00bc8580(b + 72, p->m_56, p->m_60); n += p->m_60; } return fn_00a52c10(p->m_120, b, n, 0);'%(al,z,n))
E('00a54608','P* p','P1P',O,'u32')
E('00ac8cf4','char* a, char** o, int c','PcPS_i',['void* r = 0; char* e = fn_00bcdd30(a, c); int n = e - a; if (e) { if (o) *o = e + 1; char* b = (char*)%s(n + 1); fn_00bc8580(b, a, n); b[n] = 0; r = fn_00ac8bac(b); } return r;'%al,'void* r = 0; char* e = fn_00bcdd30(a, c); u32 n = e - a; if (e) { if (o) *o = e + 1; char* b = (char*)%s(n + 1); fn_00bc8580(b, a, n); b[n] = 0; r = fn_00ac8bac(b); } return r;'%al,'void* r = 0; char* e = fn_00bcdd30(a, c); int n = e - a; char* t = e + 1; if (e) { if (o) *o = t; char* b = (char*)%s(n + 1); fn_00bc8580(b, a, n); b[n] = 0; r = fn_00ac8bac(b); } return r;'%al],'void*')
st='u32 n = fn_00a5e5f8(0); R* b = (R*)%s(n); fn_00a5ec70(b, n); b->m_68 = p->m_16; b->m_72 = p->m_20; '%al
E('00a5ea68','P* p, int i','P1Pi',['int r = -21; if (p != 0 && i >= 0) { '+st+'b->m_76 = i; b->m_64 = 2; r = fn_00a5e79c(b, p); } return r;','if (p == 0 || i < 0) return -21; '+st+'b->m_76 = i; b->m_64 = 2; return fn_00a5e79c(b, p);','int r = -21; if (p != 0 && i >= 0) { '+st+'b->m_64 = 2; b->m_76 = i; r = fn_00a5e79c(b, p); } return r;'],'int')
O=[]
for q in itertools.permutations(['b->m_84 = c; ','b->m_80 = i; ','b->m_88 = d; ','b->m_64 = 4; ','b->m_76 = i; ']): O.append('if (p == 0 || i >= 0) return -21; '+st+''.join(q)+'return fn_00a5e79c(b, p);')
E('00a5e978','P* p, int i, u32 c, u32 d','P1Pijj',O,'int')
T='int n = fn_00a971cc(a, b, 0); '
E('00a7e884','int a, int b','ii',[T+'if (n < 0) return -1; void* c = %s(n); if (n != fn_00a971cc(a, b, c)) return -1; return fn_00a7e87c(c);'%al,T+'if (n >= 0) { void* c = %s(n); if (n == fn_00a971cc(a, b, c)) return fn_00a7e87c(c); } return -1;'%al,T+'if (n < 0) return -1; void* c = %s((u32)n); if (n == fn_00a971cc(a, b, c)) return fn_00a7e87c(c); return -1;'%al],'int')
er='if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "sgxbus.c", 1855, "unknown bus setup request (%d,%d)", a, b); return 0;'
E('00a7ed18','int a, int b, void* d, void* e','iiPvS_',[T+'if (n >= 0) { void* c = %s(n); if (n == fn_00a971cc(a, b, c)) return fn_00a7eab8(c, d, e) != 0; } '%al+er,T+'if (n >= 0) { void* c = %s(n); if (n == fn_00a971cc(a, b, c)) return fn_00a7eab8(c, d, e) ? 1 : 0; } '%al+er,T+'if (n >= 0) { void* c = %s(n); if (n == fn_00a971cc(a, b, c)) return !(fn_00a7eab8(c, d, e) == 0); } '%al+er],'int')

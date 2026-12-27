exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
import itertools
t=open(S+'/u2/y26.py').read()
H='typedef __builtin_va_list va_list_; extern "C" { void fn_01056944(char*, const char*, va_list_); int fn_00a95f74(const char*); }\n'
G('00a965e8','const char* s, ...','PKcz',['char b[256]; va_list_ v; __builtin_va_start(v, s); fn_01056944(b, s, v); return fn_00a95f74(b);','va_list_ v; char b[256]; __builtin_va_start(v, s); fn_01056944(b, s, v); return fn_00a95f74(b);','char b[256]; va_list_ v; __builtin_va_start(v, s); fn_01056944(b, s, v); int r = fn_00a95f74(b); __builtin_va_end(v); return r;','char b[256]; va_list_ v; __builtin_va_start(v, s); { fn_01056944(b, s, v); } int r; r = fn_00a95f74(b); if (r) return r; return 0;'],'int')
G('00a965e8','const char* s, ...','PKcz',[(H.replace('int fn_00a95f74','long long fn_00a95f74'),'char b[256]; va_list_ v; __builtin_va_start(v, s); fn_01056944(b, s, v); return fn_00a95f74(b);'),(H.replace('int fn_00a95f74(const char*);','')+'}'.replace('}','')+stub('int','stub_00a95f74','const char*'),'char b[256]; va_list_ v; __builtin_va_start(v, s); fn_01056944(b, s, v); return stub_00a95f74(b);')],'int')
src=t[t.index("t=LS+"):t.index("for h in (t,")]
LS='struct Ls { Ls *n, *p; }; struct Hd { Ls l; int m_8; int m_12; };\n'
ns={}; exec('LS=%r\n'%LS+src,ns); h=ns['t'].replace('extern Sg g_01538a80_;','')+'Sg g_01538a80_;\n'
O=[]
L=lambda k:['g_01538a80_.m_%d.l.n = &g_01538a80_.m_%d.l;'%(k,k),'g_01538a80_.m_%d.l.p = &g_01538a80_.m_%d.l;'%(k,k),'g_01538a80_.m_%d.m_8 = -1; g_01538a80_.m_%d.m_12 = 0;'%(k,k)]
for a in (0,1):
 for b in (0,1):
  for c in (0,1):
   for cf in ('u32','const char*'):
    x=L(12);y=L(28)
    if a:x[0],x[1]=x[1],x[0]
    if b:y[0],y[1]=y[1],y[0]
    z=' '.join(x+y) if not c else ' '.join(y+x)
    O.append((h.replace('fn_00aa5bb0(u32','fn_00aa5bb0(%s'%cf),'fn_00bc80a0(&g_01538a80_, 0, 76); fn_00aa5bb0((%s)cfg, "sgx-res-nslot", &g_01538a80_.m_8, 64); g_01538a80_.m_4 = (char*)fn_00aa6780(g_01538a80_.m_8 * 424, 1); if (!g_01538a80_.m_4) return 0; %s fn_00aa4abc(&g_01538a80_.m_28, g_01538a80_.m_4, g_01538a80_.m_8, 424); g_01538a80_.m_0 = 1; return 1;'%(cf,z)))
G('00a97090','u32 cfg','j',O,'int',w=700)
# 0cf8
O=[]
t2=open(S+'/u2/y14.py').read(); exec(t2[t2.index("t=open"):t2.index("RM='''")])
X=SN+LL+'Sg g_01538b14_;\nextern "C" { void fn_00bc80a0(void*, int, u32); void fn_00aa5bb0(u32, const char*, int*, int); int fn_00aa6780(int, int); void fn_00aa4abc(Ls*, char*, int, int); }\n'
for P0 in ('g_01538b14_.m_44 = 4096; g_01538b14_.m_48 = 4096; ','g_01538b14_.m_48 = g_01538b14_.m_44 = 4096; ','g_01538b14_.m_48 = 4096; g_01538b14_.m_44 = 4096; '):
 for lp in itertools.permutations(('e->a = 4096;','e->b = 4096;','e->c = 0;','e->d = n - 1;')):
  for l2 in ('g_01538b14_.m_4.n = &g_01538b14_.m_4; g_01538b14_.m_4.p = &g_01538b14_.m_4;','g_01538b14_.m_4.p = &g_01538b14_.m_4; g_01538b14_.m_4.n = &g_01538b14_.m_4;'):
   ls=l2+' g_01538b14_.m_12 = -1; g_01538b14_.m_16 = 0; g_01538b14_.m_20.n = &g_01538b14_.m_20; g_01538b14_.m_20.p = &g_01538b14_.m_20; g_01538b14_.m_28 = -1; g_01538b14_.m_32 = 0;'
   O.append((X,'fn_00bc80a0(&g_01538b14_, 0, 700); int n; fn_00aa5bb0(cfg, "sgx-snd-nslot", &n, 128); %s for (int i = 0; i < 32; i++) { Se* e = (Se*)&g_01538b14_.m_52[i]; %s } g_01538b14_.m_40 = n; int p = fn_00aa6780(n * 576, 1); g_01538b14_.m_36 = (char*)p; if (!p) return 0; %s fn_00aa4abc(&g_01538b14_.m_20, (char*)p, g_01538b14_.m_40, 576); g_01538b14_.m_0 = 1; return 1;'%(P0,' '.join(lp),ls)))
G('00aa0cf8','u32 cfg','j',O,'int',w=700)

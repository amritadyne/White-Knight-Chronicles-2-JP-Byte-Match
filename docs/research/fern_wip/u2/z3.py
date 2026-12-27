exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
k=open(S+'/keep/hj_00a9f4dc.cpp').read().split('\n'); H='\n'.join(k[1:-3])+'\n'
H=H[:H.index('static inline float sq')]
O=[]
for b in ('float r = 0.0f; Sn* s = fn_00a9c84c(id, "GetPlayRms"); if (s) r = __builtin_sqrtf(s->m_560); return r;','Sn* s = fn_00a9c84c(id, "GetPlayRms"); float r = 0.0f; if (s) r = __builtin_sqrtf(s->m_560); return r;','Sn* s = fn_00a9c84c(id, "GetPlayRms"); return s ? __builtin_sqrtf(s->m_560) : 0.0f;','Sn* s = fn_00a9c84c(id, "GetPlayRms"); if (s) return __builtin_sqrtf(s->m_560); return 0.0f;','Sn* s = fn_00a9c84c(id, "GetPlayRms"); if (!s) return 0.0f; float v = s->m_560; return __builtin_sqrtf(v);','Sn* s = fn_00a9c84c(id, "GetPlayRms"); if (!s) return 0; float r = __builtin_sqrtf(s->m_560); return r;'):
  O.append((H,b)); O.append((H+'static inline float g(int id) { %s }\n'%b,'return g(id);')); O.append((H,b.replace('0.0f','0.0')))
G('00a9f4dc','int id','i',O,'float')
O=[]
for c in ('switch ((s8)s->m_16) { case 0: X case 3: Y }','s8 t = s->m_16; if (t == 0) { X } else if (t == 3) { Y }','switch ((s8)s->m_16) { case 0: X break; case 3: Y break; default: break; }'):
 for d in (('return fn_00a95be4(s->m_18, s->z20, s->m_544, 1, s->m_17);','return (float)((double)s->m_544 / (double)(int)s->m_24);','return 0.0f;','Sn* s = fn_00a9c84c(id, "GetPlayCurTime"); if (!s) return 0.0f; '),('r = fn_00a95be4(s->m_18, s->z20, s->m_544, 1, s->m_17);','r = (float)((double)s->m_544 / (double)(int)s->m_24);','return r;','Sn* s = fn_00a9c84c(id, "GetPlayCurTime"); float r = 0.0f; if (!s) return r; '),('r = fn_00a95be4(s->m_18, s->z20, s->m_544, 1, s->m_17);','r = (float)((double)s->m_544 / (double)(int)s->m_24);','} return r;','Sn* s = fn_00a9c84c(id, "GetPlayCurTime"); float r = 0.0f; if (s) { '),('return fn_00a95be4(s->m_18, s->z20, s->m_544, 1, s->m_17);','return (float)((double)s->m_544 / (double)(int)s->m_24);','} return 0.0f;','Sn* s = fn_00a9c84c(id, "GetPlayCurTime"); if (s) { ')):
  O.append((H,d[3]+c.replace('X',d[0]).replace('Y',d[1])+' '+d[2]))
G('00a9f65c','int id','i',O,'float')
t=DL+'typedef long long s64; struct Th { s64 m_0; u32 a, b; }; extern "C" { int fn_00aa6780(int, int); int fn_0105af68(s64*, void (*)(), int, int, u32, int, const char*); void fn_00a90f70(); }\n'+stub('void','stub_00a9064c','Th*')
e1=EE('sgxps3ps3.c',217,"can't allocate thread buffer (%s)\\n",'nm'); e2=EE('sgxps3ps3.c',226,'failed to create thread (%s)\\n','nm')
O=[]
for q in ('int q = fn_00aa6780(16, 1); Th* h = (Th*)q; if (q)','Th* h = (Th*)fn_00aa6780(16, 1); if (h)'):
 O.append((t,'if (sz <= 0) sz = 16384; %s { h->a = fn; h->b = arg; if (fn_0105af68(&h->m_0, fn_00a90f70, %s, pr, sz, 1, nm) == 0) return h; %s } else { %s } stub_00a9064c(h); return 0;'%(q,'q' if 'int q' in q else '(int)h',e2,e1)))
G('00a90e24','const char* nm, u32 fn, u32 arg, int pr, int sz','PKcjjii',O,'Th*')
H0='typedef long long s64; struct Mx { int m_0; int z; char m_8[24]; s64 q[4]; }; struct Gs { char z[304]; %s }; extern "C" void fn_0105b1c8(void*);\n'
O=[]
for st,b in (('int m_304; int z1; char m_312[8]; s64 a, b, c','if (g_01537780_.m_304) { fn_0105b1c8(g_01537780_.m_312); XX }'),):
 for g in ('Gs g_01537780_;\n','extern Gs g_01537780_;\n','extern "C" { extern Gs g_01537780_; }\n'):
  for x in ('__builtin_memset(&g_01537780_.m_304, 0, 32);','s64* p = (s64*)&g_01537780_.m_304; p[3] = 0; p[0] = 0; p[1] = 0; p[2] = 0;','s64* p = (s64*)&g_01537780_.m_304; p[0] = 0; p[1] = 0; p[2] = 0; p[3] = 0;'):
   O.append((H0%'int m_304; int z1; char m_312[8]; s64 a, b'+g,b.replace('XX',x)))
   O.append((H0%'struct Mt { int m_0, z; char m_8[24]; } m_304'+'static inline void fi(Gs::Mt* m) { if (m->m_0) { fn_0105b1c8(m->m_8); %s } }\n'%x.replace('g_01537780_.m_304','*m').replace('&*m','m')+g,'fi(&g_01537780_.m_304);'))
G('00a92888','','v',O,w=600)

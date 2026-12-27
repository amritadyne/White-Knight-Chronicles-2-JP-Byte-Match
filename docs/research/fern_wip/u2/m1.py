import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/h1.py').read(); exec(t[:t.index("H=SN+'extern")])
HS=SN+'extern "C" { Sn* fn_00a9c84c(int, const char*); void fn_00aa6e64(void*, int, int); int fn_00a9c3ac(int); }\n'
H=HS+stub('int','stub_00a9c3ac','int')+''.join(stub('void','stub_'+x,'int, int') for x in ('00a9d480','00a9dde4','00a9e92c','00a9d5b4','00a9d6e8'))+stub('void','stub_00a9f3e0','int')+stub('void','stub_00a9f28c','')
Q='int q = -128; if (x > -129) { q = x; if (x > 128) q = 128; } '
for a,t_ in (('00a9d53c','stub_00a9d480'),('00a9dfcc','stub_00a9dde4'),('00a9ea14','stub_00a9e92c'),('00a9d670','stub_00a9d5b4'),('00a9d7a4','stub_00a9d6e8')):
    E(a,'int id, int x','ii',[Q+t_+'(id, stub_00a9c3ac(q));'])
E('00a9f470','int x','i',[Q+'stub_00a9f3e0(stub_00a9c3ac(q));'])
H1=H; H+='struct Gl { char z[44]; int m_44; }; extern Gl g_01538b14_;\n'
E('00a9f3e0','int x','i',['int q = -4096; if (x > -4097) { q = x; if (x > 4096) q = 4096; } if (g_01538b14_.m_44 != q) { g_01538b14_.m_44 = q; stub_00a9f28c(); }'])
H=HS
for a,n,k in (('00a9d5b4','SetLfeSpeakerLevel',18),('00a9d6e8','SetMainSpeakerLevel',17)):
    E(a,'int id, int x','ii',['Sn* s = fn_00a9c84c(id, "%s"); if (s) { int q = -4096; if (x > -4097) { q = x; if (x > 4096) q = 4096; } fn_00aa6e64(s->m_60, %d, q); }'%(n,k)])
for a,n,k in (('00a9d934','SetWet',11),('00a9da4c','SetDry',10)):
    E(a,'int id, float v','if',['Sn* s = fn_00a9c84c(id, "%s"); if (s) { int q = 4096; if (v < 1.0f) { q = -4096; if (!(v < -1.0f)) q = (int)(v * 4096.0f); } fn_00aa6e64(s->m_60, %d, q); }'%(n,k)])
for a,n,k in (('00a9d9c0','SetWet',11),('00a9dad8','SetDry',10)):
    E(a,'int id, int x','ii',['Sn* s = fn_00a9c84c(id, "%s"); if (s) { '%n+Q+'fn_00aa6e64(s->m_60, %d, %s); }'%(k,c) for c in ('fn_00a9c3ac(q)',)])
H=HS+stub('int','stub_00a9c3ac','int')
for a,n,k in (('00a9d9c0','SetWet',11),('00a9dad8','SetDry',10)):
    E(a,'int id, int x','ii',['Sn* s = fn_00a9c84c(id, "%s"); if (s) { '%n+Q+'int k = stub_00a9c3ac(q); fn_00aa6e64(s->m_60, %d, k); }'%k])
H=HS.replace('char z42[6]; float','char z42[6]; float').replace('float m_404; };','float m_404; char z408[132]; int m_540; long long m_544; long long z552; float m_560; };').replace('short m_212, m_214, m_216; char z218[71];','short m_212, m_214, m_216; char z218[71];').replace('Sn* fn_00a9c84c','double fn_00a95be4(int, int, long long, int, int); float fn_00a78b30(float); Sn* fn_00a9c84c')
H=H.replace('int z396[2]; float m_404;','int z396[2]; float m_404;').replace('char z294[2]; u32 m_296; const char* m_300; char z304[81]; signed char m_385;','char z294[2]; u32 m_296; const char* m_300; char z304[76]; char m_380, m_381, m_382, m_383; char m_384; signed char m_385;')
for a,n,d,o in (('00a9ce3c','SetMidiCtrlMarkerRange',-1,382),('00a9cf1c','SetMidiMsgMarkerRange',0,380)):
    E(a,'int id, int x, int y','iii',['Sn* s = fn_00a9c84c(id, "%s"); if (s) { if (x < 0 || y < 0) { x = y = %d; } %s }'%(n,d,st) for st in ('s->m_%d = x; s->m_%d = y;'%(o,o+1),'s->m_%d = y; s->m_%d = x;'%(o+1,o))]+['Sn* s = fn_00a9c84c(id, "%s"); if (s) { if (x < 0 || y < 0) { x = %d; y = %d; } s->m_%d = x; s->m_%d = y; }'%(n,d,d,o,o+1)])
H+='#include <math.h>\nstatic inline float sq(float x) { float r; __asm__("fsqrts %0,%1" : "=f"(r) : "f"(x)); return r; }\n'
E('00a9f4dc','int id','i',['Sn* s = fn_00a9c84c(id, "GetPlayRms"); if (!s) return 0.0f; return __builtin_sqrtf(s->m_560);','Sn* s = fn_00a9c84c(id, "GetPlayRms"); return s ? __builtin_sqrtf(s->m_560) : 0.0f;','Sn* s = fn_00a9c84c(id, "GetPlayRms"); float r = 0.0f; if (s) r = __builtin_sqrtf(s->m_560); return r;'],'float')
O=['Sn* s = fn_00a9c84c(id, "GetPlayCurTime"); if (!s) return 0.0f; switch ((signed char)s->m_16) { case 0: return fn_00a95be4(s->m_18, s->z20, s->m_544, 1, s->m_17); case 3: return (float)((double)s->m_544 / (double)(int)s->m_24); } return 0.0f;','Sn* s = fn_00a9c84c(id, "GetPlayCurTime"); float r = 0.0f; if (s) { switch ((signed char)s->m_16) { case 0: r = fn_00a95be4(s->m_18, s->z20, s->m_544, 1, s->m_17); break; case 3: r = (double)s->m_544 / (double)(int)s->m_24; break; } } return r;','Sn* s = fn_00a9c84c(id, "GetPlayCurTime"); if (s) { if ((signed char)s->m_16 == 0) return fn_00a95be4(s->m_18, s->z20, s->m_544, 1, s->m_17); if ((signed char)s->m_16 == 3) return (double)s->m_544 / (double)(int)s->m_24; } return 0.0f;']
E('00a9f65c','int id','i',O,'float')
E('00a9c98c','int id','i',['Sn* s = fn_00a9c84c(id, "GetPlayTotalPos"); long long r = 0; if (s) { if ((unsigned)(signed char)s->m_16 <= 4) r = s->m_544 - s->m_540; } return r;','Sn* s = fn_00a9c84c(id, "GetPlayTotalPos"); if (!s) return 0; switch ((signed char)s->m_16) { case 0: case 1: case 2: case 3: case 4: return s->m_544 - s->m_540; } return 0;'],'long long')
H='struct Rg { int a, b; }; struct Gn { char z[36]; int m_36, m_40; char y[260]; int m_304; int q[1]; }; struct R2 { int m_x, m_y; }; struct Gc { char z[40]; int m_40; char y[260]; int m_304; struct { int m_0, m_4; } m_308[32]; }; extern Gc g_01538b14_; extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);\n'
w='if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxsnd.c", 3228, "invalid category sound range (%d, %d, %d)\\n", c, a, b);'
E('00a9c598','int c, int a, int b','iii',['if ((unsigned)c >= 32 || a < 0 || a > g_01538b14_.m_40 - 1 || b < 0 || b > g_01538b14_.m_40 - 1 || a > b) { %s return; } g_01538b14_.m_308[c].m_0 = a; g_01538b14_.m_308[c].m_4 = b;'%w,'if ((unsigned)c < 32 && a >= 0 && a <= g_01538b14_.m_40 - 1 && b >= 0 && b <= g_01538b14_.m_40 - 1 && a <= b) { g_01538b14_.m_308[c].m_0 = a; g_01538b14_.m_308[c].m_4 = b; } else %s'%w])

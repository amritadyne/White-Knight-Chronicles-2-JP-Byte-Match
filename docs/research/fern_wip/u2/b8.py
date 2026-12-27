exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
O=[]
L=[EE('sgxps3.c',4791,'already opened (%d,%d)\\n','k','n'),EE('sgxps3.c',4802,'unsupported format (%d)\\n','k'),EE('sgxps3.c',4811,'unsupported channels (%d)\\n','n')]
GN='g_01534ce0_'
for gv in ('struct Gv { int m_0; volatile int m_4; char z0[476]; volatile int m_484; int z1[2]; char m_496[8192]; int m_8688; s16 m_8692, m_8694; };','struct Gv { int m_0; volatile int m_4; char z0[476]; volatile int m_484; int z1[2]; s16 m_496[8][512]; int m_8688; s16 m_8692, m_8694; };','struct St { int m_0; int z1[2]; char m_12[8192]; int m_8204; s16 m_8208, m_8210; }; struct Gv { int m_0; volatile int m_4; char z0[476]; volatile int m_484; int z1[2]; char m_496[8192]; int m_8688; s16 m_8692, m_8694; };'):
 for ext in ('extern "C" { extern Gv g_01534ce0_; }','extern "C" { extern Gv g_01534ce0_[]; }','extern "C" { extern Gv g_01534ce0_[1]; }','Gv g_01534ce0_ = {1};'):
  for ms in ('fn_00bc80a0(G.m_496, 0, 8192);','fn_00bc80a0(&G.m_496[0], 0, 8192);','cl(G.m_496, 8192);','cg(&G);'):
   for wl in ('while (G.m_4 >= 0 && G.m_4 <= 5) W;','ws(&G);','wg();'):
    for rt in ('void','void*'):
     for wr in ('void','int'):
      h=DL+gv+' '+ext+'\nextern "C" { %s fn_00a935d8(double); %s fn_00bc80a0(void*, int, u32); }\nstatic inline void cl(void* p, u32 n) { fn_00bc80a0(p, 0, n); } static inline void cg(Gv* g) { fn_00bc80a0(g->m_496, 0, 8192); } static inline void ws(Gv* g) { while (g->m_4 >= 0 && g->m_4 <= 5) W; } static inline void wg() { while (G.m_4 >= 0 && G.m_4 <= 5) W; }\n'%(wr,rt)
      b='if (G.m_484) { %s return 0; } if (!((u32)k <= 1 || k == 16 || k == 17)) { %s return 0; } if ((u32)n - 1 > 1 && n != 6 && n != 8) { %s return 0; } %s G.m_484 = 1; G.m_8688 = 0; G.m_8692 = k; G.m_8694 = n; %s return 1;'%(L[0],L[1],L[2],ms,wl)
      f=lambda x:x.replace('W;','fn_00a935d8(0.001f);').replace('&G','&'+GN+('[0]' if '[' in ext else '')).replace('G.',GN+('[0].' if '[' in ext else '.'))
      O.append((f(h),f(b)))
G('00a89220','int k, int n','ii',O,'int',w=1200)

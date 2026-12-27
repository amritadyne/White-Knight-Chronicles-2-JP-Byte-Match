exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
O=[]
L=[EE('sgxps3.c',4791,'already opened (%d,%d)\\n','k','n'),EE('sgxps3.c',4802,'unsupported format (%d)\\n','k'),EE('sgxps3.c',4811,'unsupported channels (%d)\\n','n')]
for ext in ('extern "C" { extern Gv g_01534ce0_; }','Gv g_01534ce0_ = {1};'):
 for ms in ('fn_00bc80a0(G.m_496, 0, 8192);','fn_00bc80a0((char*)&G + 496, 0, 8192);','char* q = (char*)&G; q += 496; fn_00bc80a0(q, 0, 8192);','fn_00bc80a0(G.m_484 + 3, 0, 8192);'):
  for wl in ('while (G.m_4 >= 0 && G.m_4 <= 5) W;','for (;;) { if (G.m_4 < 0 || G.m_4 > 5) break; W; }','while (!(G.m_4 < 0 || G.m_4 > 5)) W;','for (; G.m_4 >= 0 && G.m_4 <= 5; ) W;','volatile int* p = &G.m_4; while (*p >= 0 && *p <= 5) W;','if (G.m_4 >= 0) do { if (G.m_4 > 5) break; W; } while (G.m_4 >= 0);','l: if (G.m_4 >= 0 && G.m_4 <= 5) { W; goto l; }','l: if (G.m_4 < 0) return 1; if (G.m_4 > 5) return 1; W; goto l;'):
   for m4 in ('struct { int m_0; volatile int m_4; };','volatile int m_0, m_4;','int m_0; volatile int m_4;'):
    for re_ in ('return 1;','return true;'):
     for wt in ('float','double'):
      h=DL+'struct Gv { %s char z0[476]; volatile int m_484; int z1[2]; char m_496[8192]; int m_8688; s16 m_8692, m_8694; }; '%m4+ext+'\nextern "C" { void fn_00a935d8(%s); void* fn_00bc80a0(void*, int, u32); }\n'%wt
      if '484 +' in ms: ms='fn_00bc80a0((void*)(&G.m_484 + 3), 0, 8192);'
      b='if (G.m_484) { %s return 0; } if (!((u32)k <= 1 || k == 16 || k == 17)) { %s return 0; } if ((u32)n - 1 > 1 && n != 6 && n != 8) { %s return 0; } %s G.m_484 = 1; G.m_8688 = 0; G.m_8692 = k; G.m_8694 = n; %s %s'%(L[0],L[1],L[2],ms,wl,re_)
      f=lambda x:x.replace('W;','fn_00a935d8(0.001f);').replace('&G','&g_01534ce0_').replace('G.','g_01534ce0_.')
      O.append((f(h),f(b)))
G('00a89220','int k, int n','ii',O,'int',w=900)

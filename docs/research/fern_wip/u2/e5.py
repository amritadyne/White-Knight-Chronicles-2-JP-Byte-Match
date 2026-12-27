exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
import itertools
for a,ty,off,off2,sz in (('00aa4ce4','Q144','m_1128','1128',144),('00aa4d38','Q64','m_104','104',64)):
 O=[]
 H1='struct Q64 { char z[64]; }; struct Q144 { char z[144]; }; struct Lp { int z[3]; int m_12[15]; }; struct Gd { char z[20]; int m_20; int y[2]; Lp m_32; Q64 m_104[16]; Q144 m_1128[1]; }; '
 for gd in ('Gd g_01538dd0_ = {1};','extern "C" { extern Gd g_01538dd0_; }'):
  for cl in ('if (k < 0) { k = g_01538dd0_.m_32.m_12[g_01538dd0_.m_20]; if (k < 0) k = 0; }','if (k < 0) k = g_01538dd0_.m_32.m_12[g_01538dd0_.m_20]; if (k < 0) k = 0;','k = id(k);'):
   for r in ('return (T*)((char*)&g_01538dd0_ + N) + k;','T* p = g_01538dd0_.M; return p + k;','T* p = g_01538dd0_.M; return &p[k];','return &((T*)((u32)&g_01538dd0_ + N))[k];','return (T*)((u32)&g_01538dd0_ + N + k * SZ);','return (T*)((u32)&g_01538dd0_.M + k * SZ);','return at(g_01538dd0_.M, k);','return (T*)(k * SZ + (int)g_01538dd0_.M);','return (T*)(k * SZ + (u32)g_01538dd0_.M);','char* p = (char*)&g_01538dd0_ + N; return (T*)(p + k * SZ);'):
    for pr in (0,1):
     r2=r.replace('T*',ty+'*').replace('M',off).replace('N',off2).replace('SZ',str(sz))
     if pr:
      if 'p = ' not in r2: continue
      i=r2.index(';')+1; b=r2[:i]+' '+cl+r2[i:]
     else: b=cl+' '+r2
     O.append((H1+gd+'\nstatic inline int id(int k) { if (k < 0) { k = g_01538dd0_.m_32.m_12[g_01538dd0_.m_20]; if (k < 0) k = 0; } return k; } static inline %s* at(%s* p, int k) { return p + k; }\n'%(ty,ty),b))
 G(a,'int k','i',O,ty+'*',w=500)

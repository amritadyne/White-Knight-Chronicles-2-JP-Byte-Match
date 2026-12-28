import os,itertools; S=os.environ['S']; from kp import *
s=open(S+'/n286.py').read(); exec(s[:s.index('\nM=[')])
TL=['if ((u32)&g_om_X[2] == 0) fn_00b975e8(1);','if ((u32)&g_om_X[0] == 0) fn_00b975e8(1);','if ((int)&g_om_X[2] == 0) g_cnt_X = 1;','__asm__ volatile("");','__asm__("");','if ((u64)&g_om_X[2] == 0) g_cnt_X = 1;','u32 e = (u32)&g_om_X[2]; if (e == (u32)&g_om_X[1]) g_cnt_X = 1;','Os_X* e = &g_om_X[2]; e -= 2; if (e != g_om_X) g_cnt_X = 1;',
'if (__builtin_constant_p(g_cnt_X)) g_cnt_X = 1;','if (__builtin_constant_p(this)) g_cnt_X = 1;','int e = 0; for (int i = 0; i < 1; ++i) e += i; if (e) g_cnt_X = e;','for (int i = 0; i < 2; ++i) ;','int e[1]; e[0] = 0; if (e[0]) g_cnt_X = 1;','struct Q { int a; } q; q.a = 0; if (q.a) g_cnt_X = 1;','__builtin_prefetch(0);','float q = 0; if (q != 0) g_cnt_X = 1;','int e[2]; int* p = e; *p = 0; if (*p) g_cnt_X = 1;']
J=[]
for b in range(len(TL)):
 for g in range(2):
  for f in (0,1):
   t='W_X::~W_X() { bool l; '+C+' '+('if (l) { %s %s } }'%(A,TL[b]) if g else 'if (l) { %s } %s }'%(A,TL[b]))+'\n'
   J.append(((hd.replace(F,FL[f])+t).replace('_X','_00bb3d74'),(b,g,f)))
R=run('00bb3d74','_ZN10W_00bb3d74D1Ev',J,['-O2']); print([(x[0],J[x[2]][1]) for x in R][:50]); open(S+'/w5.cpp','w').write(J[R[0][2]][0])

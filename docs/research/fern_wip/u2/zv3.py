from alt import *
V=[]
for T,c in (('int','int'),('void*','void*'),('u32','u32'),('s16','s16'),('s8','s8')):
  s=src('00a588bc').replace('void* m_0; int m_4;','void* m_0; %s m_4;'%T).replace('(*m_0)(int*','(*m_0)(void*')
  V.append(s)
  V.append(s.replace('if (g_015349c8_.m_4) return -1; if (!g_015349c8_.m_0) g_015349c8_.m_0 = g_01365ccc_; return','if (g_015349c8_.m_4 != 0) return -1; void* p = g_015349c8_.m_0; if (p == 0) g_015349c8_.m_0 = g_01365ccc_; return'))
  V.append(s.replace('if (g_015349c8_.m_4) return -1;','if (g_015349c8_.m_4 > 0) return -1;'))
  V.append(s.replace('if (g_015349c8_.m_4) return -1;','if (g_015349c8_.m_4 < 0) return -1;'))
run('00a588bc',V,300)
V=[]
for T in ('int','void*','u32'):
  s=src('00a3d21c').replace('int m_0; void* m_4','%s m_0; void* m_4'%T)
  for vt in ('(u64, int)','(u64, u32)'):
   for f in ('u32 r = 5; if (g_01533e90_.m_0) {','if (!g_01533e90_.m_0) return 5; u32 r; {','u32 r = 5; if (g_01533e90_.m_0 == 0) return r; {'):
    V.append(s.replace('u32 r = 5; if (g_01533e90_.m_0) {',f).replace('(u64, int)',vt))
run('00a3d21c',V,900)

import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from rl6 import *
W0=[v for v in V if 'int f(' in v and 'struct Q4' in v]
import re
X=[]
for v in W0:
  X.append(v.replace('int f(','static inline int g(').replace('// as','int f(void* a, int b, int c, Rq* p) { return g(a, b, c, p); }\n// as'))
  X.append(v.replace('int f(','static inline long g(').replace('// as','int f(void* a, int b, int c, Rq* p) { return g(a, b, c, p); }\n// as'))
  X.append(re.sub(r'\b(int|long|u32) r\b',r'\1 volatile r',v))
  X.append(v.replace('Bf s; Ob* d; Ob* e;','Bf s; Ob* d; Ob* e;').replace('int fn_00a59fdc','int fn_00a59fdc').replace('16;','(int)sizeof(Q4);'))
  X.append(re.sub(r'(\w+)->m_152 != 0','0 != \\1->m_152',v).replace('x != 0','0 != x'))
FL=[['-O2'],['-O3'],['-O1'],['-Os'],['-O2','-fno-exceptions'],['-O2','-fno-reorder-blocks'],['-O2','-fno-strict-aliasing']]
for fl in FL:
  r,D=bat.score('00a6b7bc',W0+X,fl=fl); m=min(r); print(fl,m,r.index(m)); 
  if m<14: bat.show('00a6b7bc',D[r.index(m)],500); print((W0+X)[r.index(m)][-500:])

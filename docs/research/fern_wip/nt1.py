import re,itertools,os; from ng5 import *
from par import par
F.clear()
z=open(os.environ['S']+'/hkok/00b7eec4.cpp').read(); z=z[z.index('#include'):z.index('void f(void* x)')]
z=z.replace('fl(void* x)','fl(u32 x)').replace('void* p;','u32 p;')
z=z.replace('struct Gt { char z0[672];','struct Gt { u32 y0[8]; bool b32; u32 p36[8]; float f68; char z0[600];').replace('u64 t0; bool on;','u64 t0; bool on; char z4[36]; int n2320;').replace('inline void fl(u32 x);','inline void fl(u32 x); inline void sf(float x) { f68 = x; }')
z+='extern "C" u64 fn_0105ac08(u32); extern "C" u32 fn_0105ac28(u32, u32);\n'
A=['u64 a = fn_0105ac08(K); u64 b = fn_0105ac08(K + 1); ']
K=['(g.n2320 ? 2 : 0)','(g.n2320 != 0) * 2','(g.n2320 & 1) * 2']
FD=['g.f68 = (float)(b - a) / 1000.0f / 1000.0f / 1000.0f; ','g.sf((float)(b - a) / 1000.0f / 1000.0f / 1000.0f); ','float t = b - a; t /= 1000.0f; t /= 1000.0f; t /= 1000.0f; g.f68 = t; ','float t = b - a; t = t / 1000.0f / 1000.0f / 1000.0f; g.sf(t); ']
LP=['for (int i = 0; i < 8; i++) g.p36[i] = fn_0105ac28(1, i + 4); ','for (u32 i = 0; i < 8; i++) g.p36[i] = fn_0105ac28(1, 4 + i); ',' '.join('g.p36[%d] = fn_0105ac28(1, %d);'%(i,i+4) for i in range(8))+' ']
SH=['if (ev == 0) { X } else if (ev == 1) { Y }','switch (ev) { case 0: { X break; } case 1: Y break; }']
for k,f_,l,s_,inc in itertools.product(K[:2],FD,LP,SH,('g.n2320++; ',)):
  for ty in ('int','u32'):
    x=A[0].replace('K',k)+f_+inc+l
    C('00b7f868',ty[0].replace('u','j'),z+'void f(%s ev) { %s }'%(ty,s_.replace('X',x).replace('Y','if (!g.b32) g.fl(2000);')))
if __name__=='__main__': par('00b7f868',F['00b7f868'],90)

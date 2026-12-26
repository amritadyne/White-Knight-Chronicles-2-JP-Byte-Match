import re,itertools,os; from ng5 import *
from np7 import sc
from par import par
F.clear()
z=open(os.environ['S']+'/hkok/00b7eec4.cpp').read(); z=z[z.index('#include'):z.index('void f(void* x)')]
z=z.replace('struct Gt { char z0[672];','struct Gt { char y0[76]; float f76; char y1[588]; int n668;').replace('u64 t0; bool on;','u64 t0; bool on; char z4[3]; u32 n2284; u32 n2288; int n2292, n2296, n2300; bool b2304; u64 n2312;')
SC0='static inline u64 sc0(int k) { register u64 p1 __asm__("3"); register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "=r"(p1), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }\n'
if __name__=='__main__': print(z[z.index('struct Gt'):][:420])
z+=SC0+'extern "C" u32* fn_0105ad88(u8);\n'
W=['int a = g.n2296; int b = g.n2300; while (a != b) { *fn_0105ad88(b + 66) = 0; b = (b + 1) & 1; } ','int a = g.n2296; for (int b = g.n2300; b != a; b = (b + 1) % 2) *fn_0105ad88(b + 66) = 0; ']
W=[W[0],W[0].replace('int a','u32 a').replace('int b','u32 b').replace('& 1','% 2')]
FQ=['u64 h = sc0(147); u64 d = tb() - g.n2312; g.f76 = (double)d / (double)h; ','u64 h = sc0(147); u64 d = tb() - g.n2312; g.f76 = (float)((double)d / h); ','double h = sc0(147); double d = tb() - g.n2312; g.f76 = d / h; ']
ST=['g.n2300 = a; g.b2304 = 0; g.n668++; ','g.n668++; g.n2300 = a; g.b2304 = 0; ','g.n2300 = a; g.n668++; g.b2304 = 0; ','g.b2304 = 0; g.n2300 = a; g.n668++; ']
for w,q,s_ in itertools.product(W,FQ,ST):
  for hd in ('if (g.n2292) { g.n2292 = 0; return; } ',):
    C('00b7f518','v',z+'void f() { %s%s%sg.fl((void*)2); %sg.m.lk(); g.n2284 = 0; g.m.ul(); }'%(hd,w,s_,q))
if __name__=='__main__': par('00b7f518',F['00b7f518'],90)

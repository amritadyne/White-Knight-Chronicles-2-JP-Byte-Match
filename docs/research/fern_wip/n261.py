import os; S=os.environ['S']; from swd import *
H0='#define GS_LIB\n#define GS_GROW grow\n#include "wkc2_gstring.h"\n'
AI='#define GS_AI inline __attribute__((always_inline))\n'
T_='#define GS_TIDY_DTOR\n'
D2='struct Sd : Ss { Sd(const char* q) : Ss(q) {} __attribute__((noinline)) ~Sd(); };\n'
n=0
for hn,H in (('td',T_+H0),('td+ai',AI+T_+H0),('ai',AI+H0),('no',H0)):
 for t,v in (('lit','void f() { throw std::runtime_error("bad locale name"); }'),('Ss()','void f() { throw std::runtime_error(Ss("bad locale name")); }')):
  n+=1; r=compf('_Z1fv',8100+n,H+v+'\n',['-O2']); L=r[1]
  i=[k for k,x in enumerate(L) if x.startswith('li r3,32')]; print(hn,t,len(L),' ; '.join(L[i[0]:i[0]+14]) if i else L[:5])

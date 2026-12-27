import tryd,os; S=os.environ['S']
V=[]
for bd in ('virtual ~Bs() {}','virtual ~Bs() { }  virtual int op() = 0;'):
 for h in ('int h; Dd();\n};\nDd::Dd() : h(-1) { ini(); }','int h; Dd();\n};\nDd::Dd() { h = -1; ini(); }','volatile int h; Dd();\n};\nDd::Dd() : h(-1) { ini(); }'):
  for ex in ('virtual ~Dd();','virtual ~Dd(); virtual int op();'):
   V.append('#include "wkc2.h"\nstruct Bs { %s };\nstruct Dd : Bs { %s void ini() __asm__("fn_00ae6c50"); %s\n// as ._ZN2DdC1Ev 00ae7210\n// as ._ZN2DdC2Ev 00ae730c\n'%(bd,ex,h))
for fl in (['-O2'],['-O3']):
  r=tryd.score('00ae7210',V,fl); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print('; '.join(r[i][1])[:700]); print(V[i])

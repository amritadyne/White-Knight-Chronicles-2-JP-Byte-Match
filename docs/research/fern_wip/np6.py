import np5; from np5 import *
Z=[body(s) for l,s in F['00b752a0']]
F.clear()
O='extern "C" void fn_00bc80a0(u64, int, u32);'
OV='extern "C" void fn_00bc80a0(void*, int, u32);'
for z in Z[24:32]+Z[56:64]+Z[88:96]+Z[120:128]:
  for rt in ('void','void*'):
   for t3 in ('u32','u64','unsigned long'):
    for t2 in ('int','u8'):
     if (rt,t3,t2)==('void','u32','int'): continue
     o=O if O in z else OV
     C('00b752a0','P1QjjP2SptPKhjbjjj',z.replace(o,o.replace('void fn',rt+' fn').replace('int, u32',t2+', '+t3)))
for z in Z[24:32]+Z[120:128]:
  y=z.replace(O,'').replace(OV,'')
  y=re.sub(r'fn_00bc80a0\((\(u32\))?q, 0, 2688\)','memset(q, 0, 2688)',y).replace('struct At {','extern "C" void* memset(void*, int, unsigned long) __asm__("fn_00bc80a0");\nstruct At {')
  C('00b752a0','P1QjjP2SptPKhjbjjj',y); C('00b752a0','P1QjjP2SptPKhjbjjj',y.replace('memset(q, 0, 2688)','memset(q, 0, sizeof(Q) - sizeof(R))'))
if __name__=='__main__': print(len(F['00b752a0'])); r=par('00b752a0',F['00b752a0'][-60:]+F['00b752a0'][:130],80)

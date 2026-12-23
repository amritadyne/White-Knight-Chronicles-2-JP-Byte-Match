import t2,itertools; from t2 import *
b=dict(F['00b19ab0'])['03011']; F.clear()
A0='Ar() : cap(0), n(0), d(0) {}'; assert A0 in b
for p in itertools.permutations(('cap','n','d')):
  add('b'+''.join(x[0] for x in p),b.replace(A0,'Ar() { %s }'%' '.join(x+' = 0;' for x in p)))
add('i',b)
i=b.index('struct Ar {'); 
add('r1',b.replace('struct Ar { u32 cap; u32 n; T* d; Ar() : cap(0), n(0), d(0) {}','struct Ar { u32 cap; u32 n; T* d; Ar() { ini(); } void ini() { d = 0; n = 0; cap = 0; }'))
if __name__=='__main__': main()

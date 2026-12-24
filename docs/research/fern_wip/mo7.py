import mo6
from mab import *
O={k:list(v) for k,v in F.items()}; F.clear()
from mam import main
A='u16 m = 1 << i; if (s->b) {'
F['00b2aec8']=[(k,s.replace(A,'if (s->b) { u16 m = 1 << i;')) for k,s in O['00b2aec8']]
F['00b2ad24']=[(k+str(j),s.replace(A,x)) for k,s in O['00b2ad24'] for j,x in enumerate(('u32 v = 1 << i; if (s->b) { u16 m = v;','if (s->b) { u16 m = 1 << i;'))]
if __name__=='__main__': main()

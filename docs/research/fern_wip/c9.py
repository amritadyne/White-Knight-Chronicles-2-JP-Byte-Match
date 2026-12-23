import c8; from c8 import *
F.clear()
AI='Ar() : cap(0), n(0), d(0) {}'; assert AI in b
T=['Op','int','Rx*','Ob*','void*']
b9=b.replace('template <class T> struct Ar','struct Ob; template <class T> struct Ar',1)
for mk in 'OPJ':
 m,c=V[mk]
 for x in T:
  for y in T:
   if T.index(y)>2 and T.index(x)>2 and x!=y: continue
   A_('00b20814',mk+x+y,b9.replace(M,m+' Ar<%s> a32; Ar<%s> a44;'%(x,y)).replace(C1,c))
 for q,a in {'q':'Ar() { d = 0; n = 0; cap = 0; }','r':'Ar() : cap(0), n(0) { d = 0; }','s':'Ar() { cap = 0; n = 0; d = 0; }'}.items(): A_('00b20814',mk+q,b9.replace(M,m+' Ar<Op> a32; Ar<Op> a44;').replace(C1,c).replace(AI,a))
 A_('00b20814',mk+'t',b9.replace(M,m+' Ar<Op> a32; int e, f; void* g;').replace(C1,(c.replace(' {}',', e(0), f(0), g(0) {}') if c!='{}' else ': e(0), f(0), g(0) {}')))
 A_('00b20814',mk+'u',b9.replace(M,m+' int e, f; void* g; Ar<Op> a44;').replace(C1,(c.replace(' {}',', e(0), f(0), g(0) {}') if c!='{}' else ': e(0), f(0), g(0) {}')))
if __name__=='__main__': main()

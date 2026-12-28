import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n800 import *
IB=ITC.replace('struct Ii_A {','struct Ib_A {};\nstruct Ii_A : Ib_A {')
IC=IB.replace('mutable ','')
def asg(t): return re.sub(r'f = ((?:do_)?get_\w+\(f, l, io, st, t\))',r'asn(f, \1)',t).replace('struct Tg_A {','static inline void asn(Ii_A& a, const Ii_A& b) { a = b; }\nstruct Tg_A {',1)
ID=IB.replace('struct Ib_A {}','template <class T> struct Ib_A {}').replace(': Ib_A {',': Ib_A<E> {')
if __name__=='__main__':
  sc([(mk5(w,0,s,itc=i,f=f),'%s%d%d%d'%(n,k,w,s)) for w in (0,1) for s in (0,1) for n,i in (('p',ITC),('b',IB),('c',IC),('d',ID)) for k,f in enumerate((lambda t:t,asg))])

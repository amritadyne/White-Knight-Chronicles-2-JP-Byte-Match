import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n861 import *
CO=lambda t:V['psg'](t)
def A(k): return lambda t: R(('      if (\'\\0\' < q[1]) ++q;','      '+'__asm__ volatile("" : : "r"(o)); '*k+"if ('\\0' < q[1]) ++q;"))(CO(t))
if __name__=='__main__':
  J=[(fp(J0,0,A(k)),str(k)) for k in (16,24,32,48,64,100,150,200)]
  r=run(AP,YP,J,['-O2']); print([x[:2] for x in r]); open(S+'/ng_%s.cpp'%AP,'w').write(J[r[0][2]][0])

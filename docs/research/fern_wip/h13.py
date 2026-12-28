from h12 import *
if __name__=='__main__':
  ev([(ap(bc,dc(d),ws(n,k)),'d%dn%dk%d'%(d,n,k)) for d in (60,68) for n in (20,50) for k in range(1,10)]+[(ap(bc,dc(d),ws(50,k)),'d%dn50k%d'%(d,k)) for d in (60,) for k in range(28,38)],out='gw13')
  show(open(S+'/gw13.cpp').read(),w=130)

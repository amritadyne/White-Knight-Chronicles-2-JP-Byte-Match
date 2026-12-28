from h3 import *
def gp(n): return rp((P0,'  big_((u32)i);\n'+P0),(D1,D1+'\nstatic inline __attribute__((always_inline)) void big_(u32 q_) { '+''.join('q_ = q_ * %d + 1; '%(3+i%20) for i in range(n))+'}\n'))
if __name__=='__main__':
  ev([(ap(b,gp(n)),'g%d'%n) for n in (50,100,200,300,400,500,600,700,800,900,1000,1200,1400,1700,2000,2500)],out='gw4')

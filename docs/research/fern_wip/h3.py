from h2 import *
D1='template <> inline Bs<char>::~Bs() { tidy(true, 0); }'
def dt(n): return rp((D1,'template <> inline Bs<char>::~Bs() { %s%stidy(true, 0); }'%('u32 q_ = m_n; ' if n else '',''.join('q_ = q_ * %d + 1; '%(3+i%20) for i in range(n)))))
P0="  const Mb_01034b60* p;\n"
def fp(n): return rp((P0,'  { u32 q_ = (u32)i; '+''.join('q_ = q_ * %d + 1; '%(3+i%20) for i in range(n))+'}\n'+P0))
if __name__=='__main__':
  ev([(ap(b,dt(n)),n) for n in (5,10,15,20,25,30,40,50,60,80,100,120,150)]+[(ap(b,fp(n)),'f%d'%n) for n in (50,100,200,300,400,600,800,1000,1300,1600,2000)],out='gw3')

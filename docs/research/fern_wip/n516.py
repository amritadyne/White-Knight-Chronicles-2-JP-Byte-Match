import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n515; from n515 import *
T0='int a = n.axis(); u16 s0 = n.s[0], s1 = n.s[1]; float oo = o(a), e_ = e(a); float f = e_ * (s0 / 65535.0f) + oo; '
GG='float g = e_ * (s1 / 65535.0f) + oo; '
OFF='nd = (const Nd*)(nd->off() + (u32)nd); '
SP['6']=T0+OFF+'if (!(f > c.hi(a))) { '+GG+'const Nd* h = nd + 1; if (!(g < c.lo(a))) *sp++ = h; else nd = h; } n = *nd;\n'
SP['7']=OFF+T0+'if (!(f > c.hi(a))) { '+GG+'const Nd* h = nd + 1; if (!(g < c.lo(a))) *sp++ = h; else nd = h; } n = *nd;\n'
SP['8']=T0.replace('float oo','int s0_ = s0, s1_ = s1; float oo').replace('(s0 /','(s0_ /')+OFF+'if (!(f > c.hi(a))) { '+GG.replace('s1','s1_')+'const Nd* h = nd + 1; if (!(g < c.lo(a))) *sp++ = h; else nd = h; } n = *nd;\n'
E.update({'f':'(int)(n.w + 1) < 0','g':'(int)n.w + 1 == (int)0x80000000','h':'n.w + 0x80000001u == 0','i':'~n.w == 0x80000000u','j':'(n.w << 1) == 0xfffffffeu','k':'(n.w & 0x7fffffff) == 0x7fffffffu'})
if __name__=='__main__':
  J=[(mk3(*k),'_'.join(k)) for k in itertools.product(LQ,E,'678','0j','w')]
  r=run('01023548',SY3,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:900] if z_[0]>9000 else '') for z_ in r][:40]); open(S+'/w100.cpp','w').write(J[r[0][2]][0])

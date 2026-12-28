import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n512; from n512 import *
B3=BODY2
OLD=B3[B3.index('      int a = n.axis();'):B3.index('    }\n  }\ndone:')]
T0='int a = n.axis(); float oo = o(a), e_ = e(a); float f = e_ * (n.s[0] / 65535.0f) + oo; '
GG='float g = e_ * (n.s[1] / 65535.0f) + oo; '
SP={'0':OLD,
 '1':T0+'const Nd* l = (const Nd*)((const char*)nd + nd->off()); if (f > c.hi(a)) nd = l; else { '+GG+'if (g < c.lo(a)) nd = l + 1; else { *sp++ = l + 1; nd = l; } } n = *nd;\n',
 '2':T0+'nd = (const Nd*)((const char*)nd + nd->off()); if (!(f > c.hi(a))) { '+GG+'if (g < c.lo(a)) nd++; else *sp++ = nd + 1; } n = *nd;\n',
 '3':T0+'nd = (const Nd*)((const char*)nd + nd->off()); if (f > c.hi(a)) { n = *nd; continue; } '+GG+'if (g < c.lo(a)) { nd++; n = *nd; continue; } *sp++ = nd + 1; n = *nd;\n',
 '4':T0+'const Nd* l = (const Nd*)((const char*)nd + nd->off()); if (f > c.hi(a)) { nd = l; n = *nd; continue; } '+GG+'const Nd* h = l + 1; if (g < c.lo(a)) { nd = h; n = *nd; continue; } *sp++ = h; nd = l; n = *nd;\n',
 '5':T0+'nd = (const Nd*)((const char*)nd + nd->off()); if (!(f > c.hi(a))) { '+GG+'const Nd* h = nd + 1; if (!(g < c.lo(a))) *sp++ = h; else nd = h; } n = *nd;\n'}
W3='*w = key; w++; c_++; if (c_ >= max) goto done;'
LQ={'a':CAL+'if (out) if ('+A1+') { '+W3+' }','b':'if (out) { '+CAL+'if ('+A1+') { '+W3+' } }','d':CAL+'if ('+A1+') { if (out) { '+W3+' } }','m':CAL+'bool hit = '+A1+'; if (out) { if (hit) { '+W3+' } }'}
def mk2(eo,sz,lp,e,sp): 
  t=BODY2.replace(OLD,'      '+SP[sp])
  return head+MEM+t.replace('@EO',EO[eo]).replace('@SZ',SZ[sz]).replace('@LP',LQ[lp]).replace('@E',E[e]).replace('@G',G['a']).replace('@ND',C_['a'][0]+' const Nd* nd = this->nd; const Pr* p = pr;').replace('@C',C_['a'][1]+' Kt* w = out;')
if __name__=='__main__':
  J=[(mk2(*k),'_'.join(k)) for k in itertools.product('x','b',LQ,E,SP)]
  r=run('01023548',SY3,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:900] if z_[0]>9000 else '') for z_ in r][:32]); open(S+'/w98.cpp','w').write(J[r[0][2]][0])

from co15 import *
from hv import OPT
A0='    if (0 < n && grow(k = m_n + n)) { chassign(m_n, n, c); eos(k); }\n    return *this;'
AP={'0':A0,'1':A0.replace('if (0 < n && grow(k = m_n + n)) {','if (n != 0 && grow(k = m_n + n)) {'),'2':'    if (0 < n) { k = m_n + n; if (grow(k)) { chassign(m_n, n, c); eos(k); } }\n    return *this;','3':'    if (!(0 < n)) return *this;\n    k = m_n + n; if (grow(k)) { chassign(m_n, n, c); eos(k); }\n    return *this;','4':'    if (0 < n && grow(k = m_n + n, false)) { chassign(m_n, n, c); eos(k); }\n    return *this;'}
assert A0 in HP
def m16(t,r,i,lo,o,a,x=0,e=1,d=0,ft='0'):
  s=m15(t,r,i,lo,x,e,d,ft).replace(A0,AP[a])
  for q in o: s=OPT[q](s)
  return s
if __name__=='__main__':
  J=[(m16(t,r,i,lo,o,a),t+r+i+lo+'_'+o+'_'+a) for t in ('k9','k7','kF') for r in '0' for i in 'rs' for lo in 'ahx' for o in ('','t','c','m','k','tc','mk','tcmk') for a in AP]
  print(len(J)); s=evm(J,top=14,out='co16'); msd(s); show(s,w=1600)

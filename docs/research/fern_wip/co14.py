from co10 import *
from ms import *
TT={ 'k7':'u32 k = @; c = k; if (({ const u32& z_ = k; s.size() >= z_; })) break;',
'k8':'u32 k = @; if (({ const u32& z_ = k; s.size() >= z_; })) { c = k; break; } c = k;',
'k9':'c = @; u32 k = c; if (({ const u32& z_ = k; s.size() >= z_; })) break;',
'c7':'c = @; if (({ const u32& z_ = c; s.size() >= z_; })) break;',
'cA':'if (s.fits(c = @)) break;','cB':'if (s.fits2(@, c)) break;','cC':'c = @; if (Bs<E>::ge(s.size(), c)) break;','cD':'if (Bs<E>::ge(s.size(), c = @)) break;',
'cE':'c = @; if (s.size() < c) continue; else break;','kF':'const u32& k = @; c = k; if (s.size() >= k) break;','kG':'const u32& k = @; c = k; if (s.size() >= c) break;',
'kH':'const u32& k = (c = @); if (s.size() >= k) break;','kI':'u32& k = (c = @); if (s.size() >= k) break;',
'kJ':'if (({ const u32& z_ = @; c = z_; s.size() >= z_; })) break;','kK':'if (({ const u32 z_ = @; c = z_; Bs<E>::ge(s.size(), z_); })) break;','kL':'c = @; if (Bs<E>::ges(&s, c)) break;','kM':'c = @; if (s.fitv(c)) break;','kN':'c = @; volatile int q = 0; if (s.fitv(c)) break;'}
EX2='bool fits(const u32& n) const { return m_n >= n; }\n  bool fitv(u32 n) const { return m_n >= n; }\n  bool fits2(const u32& n, u32& c) const { c = n; return m_n >= n; }\n  static bool ge(const u32& a, const u32& b) { return a >= b; }\n  static bool ges(const Bs* a, const u32& b) { return a->m_n >= b; }\n  '
def m14(t,r,i='0',ft='0'):
  L='for (c = l - f; 0 < c; ) { s.resize(c); '+TT[t].replace('@',C)+' }'
  return (HP+b_+FT[ft].replace('@@',L)).replace(RO,EX2+RZ[r])
if __name__=='__main__':
  J=[(m14(t,r),t+r) for t in TT for r in '0abcdefgimn']
  print(len(J)); s=evm(J,top=24,out='co14'); msd(s); show(s,w=160)

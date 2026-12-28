#include "wkc2.h"
#include "wkc2_xstring.h"
template <> Bs<char>& Bs<char>::replaced(u32 o, u32 n0, const char* q, u32 n) {
  if (inside(q)) { replace(o, n0, *this, q - my(), n); return *this; }
  if (m_n < o) ((Xb*)this)->xran();
  if (m_n - o < n0) n0 = m_n - o;
  if ((u32)-1 - n <= m_n - n0) ((Xb*)this)->xlen();
  u32 m = m_n - n0 - o;
  if (n < n0) T::mov(my() + o + n, my() + o + n0, m);
  u32 k;
  if ((0 < n || 0 < n0) && grow(k = m_n + n - n0)) {
    if (n0 < n) T::mov(my() + o + n, my() + o + n0, m);
    T::cpy(my() + o, q, n);
    eos(k);
  }
  return *this;
}
// as ._ZN2BsIcE8replacedEjjPKcj 0104b044

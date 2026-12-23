#include "wkc2.h"
#define XS_ERASED
#include "wkc2_xstring.h"
template <> Ss& Ss::erased(u32 off, u32 n) {
  if (m_n < off) ((Xb*)this)->xran();
  u32 k = m_n - off; if (k < n) n = k;
  if (0 < n) {
    T::mov(my() + off, my() + off + n, m_n - off - n);
    u32 s = m_n - n; eos(s);
  }
  return *this;
}

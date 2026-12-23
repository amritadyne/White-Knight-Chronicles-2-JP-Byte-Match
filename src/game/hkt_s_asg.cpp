#include "wkc2.h"
#include "wkc2_xstring.h"
template <> Ws& Ws::assignd(const Ws& s, u32 o, u32 n) {
  if (s.size() < o) ((Xb*)this)->xran();
  u32 k = s.size() - o;
  if (n < k) k = n;
  if (this == &s) erase((u32)(o + k)), erase(0, o);
  else if (grow(k)) { T::cpy(my(), s.my() + o, k); eos(k); }
  return *this;
}

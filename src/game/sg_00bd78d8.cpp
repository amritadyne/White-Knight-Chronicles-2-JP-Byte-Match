#include "wkc2_gstring.h"
template <class E> Bs<E>& Bs<E>::assign_(const Bs& s, u32 o, u32 n) {
    if (s.size() < o) ((Xb*)this)->xran();
    u32 k = s.size() - o;
    if (n < k) k = n;
    if (this == &s) erase((u32)(o + k)), erase(0, o);
    else if (growi(k)) { T::cpy(my(), s.my() + o, k); eos(k); }
    return *this;
}
template Ss& Ss::assign_(const Ss& s, u32 o, u32 n);

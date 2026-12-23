#include "wkc2_ref.h"

struct T { char p[152]; Ref<2> r; int a, b; void set(const Ref<2>& x, int k, int j); };
void T::set(const Ref<2>& x, int k, int j) { r = x; a = k; b = j; }
// as ._ZN1T3setERK3RefILi2EEii 0068cf10

// flags: -O2
#include "wkc2_gvector.h"

// std::vector<elem_00c3175c>::_Insert_n: insert n copies of a value.
struct elem_00c3175c { char a[32]; u32 b; };
template void Vec<elem_00c3175c>::insert_n(Vec<elem_00c3175c>::It w, u32 n, const elem_00c3175c& v);

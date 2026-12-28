// flags: -O2
#include "wkc2_gvector.h"

// std::vector<elem_00c31f48>::_Insert_n: insert n copies of a value.
// (The declarations below only shift GCC's numbering, as the original file's did.)
struct user0_00c31f48;
struct elem_00c31f48 { u16 a[2]; };
template void Vec<elem_00c31f48>::insert_n(Vec<elem_00c31f48>::It w, u32 n, const elem_00c31f48& v);

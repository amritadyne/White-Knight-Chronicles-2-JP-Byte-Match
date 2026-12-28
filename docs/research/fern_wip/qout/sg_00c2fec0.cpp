// flags: -O2
#define GV_COPY_CALL
#include "wkc2_gvector.h"

// std::vector<elem_00c2fec0>::_Insert_n: insert n copies of a value.
struct elem_00c2fec0 { u16 a[2]; };
template void Vec<elem_00c2fec0>::insert_n(Vec<elem_00c2fec0>::It w, u32 n, const elem_00c2fec0& v);

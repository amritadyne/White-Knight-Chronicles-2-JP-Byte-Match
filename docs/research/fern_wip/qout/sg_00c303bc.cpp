// flags: -O2
#define GV_COPY_CALL
#include "wkc2_gvector.h"

// std::vector<elem_00c303bc>::_Insert_n: insert n copies of a value.
struct elem_00c303bc { u16 a[2]; };
template void Vec<elem_00c303bc>::insert_n(Vec<elem_00c303bc>::It w, u32 n, const elem_00c303bc& v);

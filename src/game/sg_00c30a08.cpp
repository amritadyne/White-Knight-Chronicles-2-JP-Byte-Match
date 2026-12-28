// flags: -O2
#define GV_COPY_CALL
#include "wkc2_gvector.h"

// std::vector<elem_00c30a08>::_Insert_n: insert n copies of a value.
// (The declarations below only shift GCC's numbering, as the original file's did.)
struct user0_00c30a08;
struct user1_00c30a08;
struct user2_00c30a08;
struct user3_00c30a08;
struct user4_00c30a08;
struct elem_00c30a08 { u16 a[2]; };
template void Vec<elem_00c30a08>::insert_n(Vec<elem_00c30a08>::It w, u32 n, const elem_00c30a08& v);

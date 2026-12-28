// flags: -O2
#include "wkc2_gvector.h"

// std::vector<elem_00c32b8c>::_Insert_n: insert n copies of a value.
// (The declarations below only shift GCC's numbering, as the original file's did.)
struct user0_00c32b8c;
struct user1_00c32b8c;
struct user2_00c32b8c;
struct user3_00c32b8c;
struct user4_00c32b8c;
struct user5_00c32b8c;
struct user6_00c32b8c;
struct user7_00c32b8c;
struct user8_00c32b8c;
struct user9_00c32b8c;
struct user10_00c32b8c;
struct elem_00c32b8c { u8 a[2]; u16 b; };
template void Vec<elem_00c32b8c>::insert_n(Vec<elem_00c32b8c>::It w, u32 n, const elem_00c32b8c& v);

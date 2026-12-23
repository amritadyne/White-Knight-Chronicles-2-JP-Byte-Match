/* An array of 40 members copied one by one (a 64-bit index: GCC then keeps the
   multiplication). */
#include "wkc2.h"

struct Member {
    char bytes[203];
};
struct Members {
    Member list[40];
};
extern "C" {
static __attribute__((noinline)) void stub_005940a8(Member& a, const Member& b) { __asm__ volatile ("" : : "r"(&a), "r"(&b)); }
void fn_00595618(Members* a, const Members* b) {
    for (u64 i = 0; i < 40; i++) {
        stub_005940a8(a->list[i], b->list[i]);
    }
}
}

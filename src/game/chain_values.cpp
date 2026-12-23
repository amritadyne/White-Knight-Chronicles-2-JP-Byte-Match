// Steps `count` links along one of a node's four chains and returns the value
// of the node after that.
#include "wkc2.h"

struct chain_node {
    char pad_0[48];
    u32 value;
    char pad_34[4];
    chain_node* links[4];
};

extern "C" {

static chain_node* __attribute__((noinline)) stub_0004ccf0(int p0, int p1, int p2) { chain_node* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

#define VALUE_ALONG_CHAIN(address, link)                 \
    u32 address(int a0, int a1, int a2, u32 count) {     \
        chain_node* p = stub_0004ccf0(a0, a1, a2);       \
        if (!p)                                          \
            return 0;                                    \
        for (; count; count--) {                         \
            p = p->links[link];                          \
            if (!p)                                      \
                return 0;                                \
        }                                                \
        p = p->links[link];                              \
        return p ? p->value : 0;                         \
    }

VALUE_ALONG_CHAIN(fn_0004d824, 3)
VALUE_ALONG_CHAIN(fn_0004d8c4, 2)
VALUE_ALONG_CHAIN(fn_0004d964, 1)
VALUE_ALONG_CHAIN(fn_0004da04, 0)
}

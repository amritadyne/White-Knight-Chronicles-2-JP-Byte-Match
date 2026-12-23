// An item's data, when the item is of the wanted kind.
#include "wkc2.h"

struct kind_item {
    char pad_0[16];
    char data[28];
    u32 flags;
};

extern "C" {

static kind_item* __attribute__((noinline)) stub_0004e8d0(int a, int b, int c, int d) {
    kind_item* r;
    __asm__ volatile ("" : "=r"(r) : "r"(a), "r"(b), "r"(c), "r"(d));
    return r;
}

char* fn_0004eb20(int a, int b, int c, int d) {
    kind_item* item = stub_0004e8d0(a, b, c, d);
    if (!item) return 0;
    char* data = item->data;
    if ((item->flags & 0x70000) != 0x10000) return 0;
    return data;
}

char* fn_0004ee78(int a, int b, int c, int d) {
    kind_item* item = stub_0004e8d0(a, b, c, d);
    if (!item) return 0;
    char* data = item->data;
    if ((item->flags & 0x70000) != 0x20000) return 0;
    return data;
}

char* fn_0004eed8(int a, int b, int c, int d) {
    kind_item* item = stub_0004e8d0(a, b, c, d);
    if (!item) return 0;
    char* data = item->data;
    if ((item->flags & 0x70000) != 0x30000) return 0;
    return data;
}

}

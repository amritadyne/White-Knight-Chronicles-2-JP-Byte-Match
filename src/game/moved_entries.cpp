// Moves an entry by the difference from its old position.
#include "wkc2.h"

struct moved_entry {
    char pad_0[4];
    float x;
    float y;
};

extern "C" {

static moved_entry* __attribute__((noinline)) stub_0004ccf0(int p0, int p1, int p2) { moved_entry* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
static int __attribute__((noinline)) stub_00048ca4(int p0, moved_entry* p1, short* p2, short* p3) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; }

void fn_0004e3b4(int a, int b, int c, int position) {
    moved_entry* e = stub_0004ccf0(a, b, c);
    if (e) {
        short x, y;
        stub_00048ca4(a, e, &x, &y);
        e->y += (short)position - y;
    }
}

void fn_0004e444(int a, int b, int c, int position) {
    moved_entry* e = stub_0004ccf0(a, b, c);
    if (e) {
        short x, y;
        stub_00048ca4(a, e, &x, &y);
        e->x += (short)position - x;
    }
}

}

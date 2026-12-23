// Reads an entry from the side that is not in use.
#include "wkc2.h"

struct side_owner {
    char pad_0[4320];
    void* data;
};

extern "C" {

int fn_001cf4ec(void*, void*);
static int __attribute__((noinline)) stub_007e5658(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static int __attribute__((noinline)) stub_007e60c0(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static char* __attribute__((noinline)) stub_007e55a0(void* p0, u8 p1, short p2) { char* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
static int __attribute__((noinline)) stub_007e5580(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static char* __attribute__((noinline)) stub_007e54c8(void* p0, u8 p1, short p2) { char* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

int fn_007e77d4(side_owner* s, int i) {
    if (!s->data) return -1;
    if ((short)i >= stub_007e5658(s)) return -2;
    char* e = stub_007e55a0(s, stub_007e60c0(s) ^ 1, (short)i);
    if (!e) return -3;
    fn_001cf4ec(s->data, e + 8);
    return 0;
}

int fn_007e787c(side_owner* s, int i) {
    if (!s->data) return -1;
    if ((short)i >= stub_007e5580(s)) return -2;
    char* e = stub_007e54c8(s, stub_007e60c0(s) ^ 1, (short)i);
    if (!e) return -3;
    fn_001cf4ec(s->data, e + 8);
    return 0;
}

}

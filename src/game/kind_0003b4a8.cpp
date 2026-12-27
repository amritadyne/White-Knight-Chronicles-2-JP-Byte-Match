/* A value written as the kind both sides can be converted to. */
#include "wkc2.h"

struct Kind {
    u32 v;
    u32 w;
};
struct Object {
    u8 kind;
};
extern "C" {
static __attribute__((noinline)) void stub_0003a028(Kind* k, u8 v) { __asm__ volatile ("" : : "r"(k), "r"(v)); }
static __attribute__((noinline)) void stub_0003a124(Kind* k, int v) { __asm__ volatile ("" : : "r"(k), "r"(v)); }
static __attribute__((noinline)) int stub_0003ac68(const Kind* a, const Kind* b) { int r; __asm__ volatile ("" : "=r"(r) : "r"(a), "r"(b)); return r; }
static __attribute__((noinline)) void stub_00039fb8(Object* a, s8 b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
static __attribute__((noinline)) void stub_0003a020(Object* a, s8 b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
static __attribute__((noinline)) void stub_0003a078(Object* a, s8 b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
static __attribute__((noinline)) void stub_0003a0d0(Object* a, s8 b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
static __attribute__((noinline)) void stub_0003a120(Object* a, s8 b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
static __attribute__((noinline)) void stub_0003a174(Object* a, s8 b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
static __attribute__((noinline)) void stub_0003a20c(Object* a, s8 b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
void fn_0003b4a8(Object* a, s8 b) {
    Kind wanted;
    Kind kind;
    stub_0003a028(&kind, a->kind);
    stub_0003a124(&wanted, 0);
    switch ((u8)stub_0003ac68(&kind, &wanted)) {
    case 0:
        stub_00039fb8(a, b);
        break;
    case 1:
        stub_0003a020(a, b);
        break;
    case 2:
        stub_0003a078(a, b);
        break;
    case 3:
        stub_0003a0d0(a, b);
        break;
    case 4:
        stub_0003a120(a, b);
        break;
    case 5:
        stub_0003a174(a, b);
        break;
    case 6:
        stub_0003a20c(a, b);
        break;
    }
}
}

// Says whether all four parts of a vector pass a test.
#include "wkc2.h"

extern "C" {
static int __attribute__((noinline)) stub_0006e634(float x) { int r; __asm__ volatile ("" : "=r"(r) : "f"(x)); return r; }
static int __attribute__((noinline)) stub_0018a29c(float x) { int r; __asm__ volatile ("" : "=r"(r) : "f"(x)); return r; }

int fn_0006e930(vec* a) {
    vec v = *a;
    if (!(u8)stub_0006e634(vec_extract(v, 0))) return 0;
    if (!(u8)stub_0006e634(vec_extract(v, 1))) return 0;
    if (!(u8)stub_0006e634(vec_extract(v, 2))) return 0;
    return (u8)stub_0006e634(vec_extract(v, 3)) != 0;
}

int fn_0018b084(vec* a) {
    vec v = *a;
    if (!(u8)stub_0018a29c(vec_extract(v, 0))) return 0;
    if (!(u8)stub_0018a29c(vec_extract(v, 1))) return 0;
    if (!(u8)stub_0018a29c(vec_extract(v, 2))) return 0;
    return (u8)stub_0018a29c(vec_extract(v, 3)) != 0;
}

int fn_0018b148(vec* a) {
    vec v = *a;
    if (!(u8)stub_0018a29c(vec_extract(v, 0))) return 0;
    if (!(u8)stub_0018a29c(vec_extract(v, 1))) return 0;
    if (!(u8)stub_0018a29c(vec_extract(v, 2))) return 0;
    return (u8)stub_0018a29c(vec_extract(v, 3)) != 0;
}

}

/* An entry looked up, or made when there is none, and its position and size set. */
#include "wkc2.h"

struct Entry {
    char pad_0[48];
    vector float position;
    char pad_40[20];
    float size;
};
extern "C" {
static __attribute__((noinline)) Entry* stub_000197e4(int p0, int p1) { Entry* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static __attribute__((noinline)) Entry* stub_0001983c(int p0, int p1) { Entry* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
bool fn_0001f63c(int a, int b, vector float v, float f) {
    Entry* e = stub_000197e4(a, b);
    if (!e) {
        e = stub_0001983c(a, b);
        if (!e) {
            return false;
        }
    }
    e->size = f;
    e->position = v;
    return true;
}
}

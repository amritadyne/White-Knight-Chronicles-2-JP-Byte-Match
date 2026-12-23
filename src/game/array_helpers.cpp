// Small helpers over arrays: clearing, setting and searching.
#include "wkc2.h"

struct cleared_tables {
    char pad_0[15360];
    u16 f_3c00[128];
    char pad_3d00[1440];
    u16 f_42a0[16];
};

struct tables_owner {
    u32 f_0;
    cleared_tables* tables;
};

struct slot_flags {
    char pad_0[24168];
    u8 on[11];
};

struct far_shorts {
    char pad_0[70484];
    short a;
    short b;
    char pad_4[52];
    short c;
    short e;
    short d;
};

// a file in memory: a table of vectors, found through its header
struct vector_file {
    char pad_0[16];
    int stride_at;
    char pad_14[40];
    int vectors_at;
};

struct vector_view {
    int** base;
    int offset;
};

struct vector_value {
    vec v;
};

struct slot_record {
    u32 f_0;
    char pad_4[102];
    u8 on;
    char pad_6b[57];
};

struct slot_records {
    u32 f_0;
    slot_record r[8];
};

extern "C" {

int fn_003d549c(tables_owner* a0) {
    cleared_tables* t = a0->tables;
    if (!t) return 0;
    for (int i = 0; i < 128; i++) t->f_3c00[127 - i] = 0;
    return 1;
}

int fn_003d57ec(tables_owner* a0) {
    cleared_tables* t = a0->tables;
    if (!t) return 0;
    for (int i = 0; i < 16; i++) t->f_42a0[15 - i] = 0;
    return 1;
}

// one slot, or the first ten at once
void fn_00019664(slot_flags* a0, int slot, u8 on) {
    if (slot == 12) {
        for (int i = 0; i < 10; i++) a0->on[i] = on;
    } else if ((u32)slot <= 10) {
        a0->on[slot] = on;
    }
}

void fn_0075b80c(far_shorts* a0, u16 a, u16 b, u16 c, u16 d) {
    short* p = &a0->a;
    p[0] = a;
    p[1] = b;
    p[28] = c;
    p[30] = d;
}

// the first of the sorted keys that is not below k
int fn_0028121c(int k, int* keys, int n) {
    n--;
    for (int i = 0; i < n; i++) if (keys[i] >= k) return i;
    return n;
}

vector_value fn_002dc5b4(vector_view* a0, int i) {
    char* file = (char*)(a0->offset + **a0->base);
    vector_file* h = (vector_file*)file;
    int stride = *(int*)(file + h->stride_at);
    int at = i * stride + h->vectors_at;
    return *(vector_value*)(at + (int)file);
}

static short __attribute__((noinline)) stub_003f4320(slot_records* p0, int p1, int p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
static void __attribute__((noinline)) stub_003f5560(slot_records* p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
static int __attribute__((noinline)) stub_003f6a50(slot_records* p0, u8 p1, slot_record p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "m"(p2)); return r; }

void fn_003f6ba4(slot_records* a0, int a1, int a2, u8 a3) {
    slot_record r = a0->r[stub_003f4320(a0, a1, a2)];
    stub_003f5560(a0, a1, a2);
    stub_003f6a50(a0, a3, r);
}

}

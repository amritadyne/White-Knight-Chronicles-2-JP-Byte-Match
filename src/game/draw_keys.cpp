// Draws with a key made of a record and an offset.
#include "wkc2.h"

struct draw_key {
    char* record;
    u32 offset;
};

extern "C" {

int fn_00a41278(int, void*, int);
int fn_00a413ac(int, int);
int fn_00a4163c(int, void*);
static __attribute__((noinline)) void stub_00a7338c(int p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

void fn_00a73c9c(int a, char** b) {
    char* record = *b;
    draw_key key = { record, 172 };
    stub_00a7338c(a, &key);
    fn_00a4163c(a, record + 172);
    fn_00a41278(a, record + 176, 21);
    fn_00a413ac(a, 3);
}

void fn_00a73dd0(int a, char** b) {
    char* record = *b;
    draw_key key = { record, 172 };
    stub_00a7338c(a, &key);
    fn_00a4163c(a, record + 172);
    fn_00a41278(a, record + 176, 21);
    fn_00a413ac(a, 3);
}

void fn_00a741bc(int a, char** b) {
    char* record = *b;
    draw_key key = { record, 172 };
    stub_00a7338c(a, &key);
    fn_00a4163c(a, record + 172);
    fn_00a41278(a, record + 176, 21);
    fn_00a413ac(a, 3);
}

void fn_00a74438(int a, char** b) {
    char* record = *b;
    draw_key key = { record, 172 };
    stub_00a7338c(a, &key);
    fn_00a4163c(a, record + 172);
    fn_00a41278(a, record + 176, 21);
    fn_00a413ac(a, 3);
}

}

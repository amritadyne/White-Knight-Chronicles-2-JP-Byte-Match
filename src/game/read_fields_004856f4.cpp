/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" void* fn_0003f3ec(char*, char*);
struct Record {
    int a;
    void* b;
    bool c;
};

struct Manager {
    char pad_1[384];
    void* ok;
    Record* recs;
    u32 count;
    u32 cur;
};

extern Manager* g_004856f4_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_004856f4(Value* args) {
    if (!g_004856f4_0->ok) {
        return 0;
    }
    if (!g_004856f4_0->recs) {
        return 0;
    }
    if (!g_004856f4_0->count) {
        return 0;
    }
    if (g_004856f4_0->cur >= g_004856f4_0->count) {
        return 0;
    }
    int x = fn_00041b4c(args++);
    char* size = fn_00041bd0(args);
    Record* r = &g_004856f4_0->recs[g_004856f4_0->cur];
    r->a = x;
    r->b = fn_0003f3ec(size, size);
    r->c = 0;
    g_004856f4_0->cur++;
    return 1;
}
}

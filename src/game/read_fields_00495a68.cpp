/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" void* fn_0037a3c4(void*, int);
extern char F_[];

extern "C" {
int fn_00bc3120(char*, const char*, ...);
u32 fn_000343e0(void*, char*, int, int, int);
}
union Any {
    int i;
    char c[4];
};

struct Record {
    u32 id;
    char pad_1[96];
    char* size;
    u16 b;
    u16 c;
    char pad_2[44];
};

struct Manager {
    char pad_3[28];
    void* heap;
    Record* recs;
    int count;
    int cur;
};

extern Manager* g_00495a68_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_00495a68(Value* args) {
    if (!g_00495a68_0->heap) {
        return 0;
    }
    if (!g_00495a68_0->recs) {
        return 0;
    }
    if (!g_00495a68_0->count) {
        return 0;
    }
    void* heap_ptr = fn_0037a3c4(g_00495a68_0->heap, 1);
    if (!heap_ptr) {
        return 0;
    }
    char* size = fn_00041bd0(args++);
    int x = fn_00041b4c(args++);
    int y = fn_00041b4c(args++);
    Record* r = &g_00495a68_0->recs[g_00495a68_0->cur];
    *(char**)&r->size = size;
    if (!size) {
        char b[256];
        fn_00bc3120(b, F_, r->id);
        *(u32*)&r->size = fn_000343e0(heap_ptr, b, 0, 0, 0);
    }
    r->b = x;
    r->c = y;
    return 1;
}
}

/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
float fn_00041b94(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}
struct It {
    int a, b, c, d;
};

struct Record {
    char pad_1[48];
    It* list;
    u16 count, cur;
    char pad_2[24];
};

struct Manager {
    char pad_3[8];
    u8 k;
    char pad_4[3];
    void* h1;
    char pad_5[4];
    int c1;
    Record* r1;
    void* h2;
    char pad_6[4];
    int c2;
    Record* r2;
};

extern Manager* g_0044df5c_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
float fn_00041b94(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_0044df5c(Value* args) {
    Record* r;
    if (g_0044df5c_0->k) {
        r = &g_0044df5c_0->r2[g_0044df5c_0->c2];
    } else {
        r = &g_0044df5c_0->r1[g_0044df5c_0->c1];
    }
    int v = fn_00041b4c(args);
    if (r->list) {
        if (r->count <= r->cur) {
            return 1;
        }
        r->list[r->cur].a = v;
        return 1;
    }
    r->list = 0;
    r->cur = 0;
    r->count = 1;
    void* heap_ptr;
    if (g_0044df5c_0->k) {
        heap_ptr = fn_0037a39c(g_0044df5c_0->h2, 0);
    } else {
        heap_ptr = fn_0037a39c(g_0044df5c_0->h1, 0);
    }
    if (!heap_ptr) {
        return 0;
    }
    if (r->count) {
        u32 size = r->count * 16;
        if (size) {
            r->list = (It*)fn_00031c3c(heap_ptr, size, 16, 0);
            fn_00bc2f30(r->list, 0, size);
        } else {
            r->list = 0;
        }
    }
    if (r->list) {
        r->list[r->cur].a = v;
    }
    return 1;
}
}

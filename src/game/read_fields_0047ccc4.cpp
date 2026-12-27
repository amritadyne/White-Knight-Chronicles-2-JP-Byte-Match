/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" void* fn_0037a3c4(void*, int);
union Any {
    int i;
    float f;
    u32 u;
    char* size;
};

struct Sub {
    char* a;
    char* b;
    Any c, d;
    int u[2];
    u8 e;
    float f[4];
    int z_;
};

struct Record {
    char pad_1[12];
    Sub* list;
};

struct Manager {
    int k;
    char pad_2[196];
    void* heap;
    int count;
    int cur;
    Record* recs;
};

extern Manager* g_0047ccc4_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
float fn_00041b94(Value*);
void* fn_0037a39c(void*, int);
}

extern "C" {
int fn_0047ccc4(Value* args, int argc) {
    if (!g_0047ccc4_0->heap) {
        return 0;
    }
    if (!g_0047ccc4_0->recs) {
        return 0;
    }
    if (!g_0047ccc4_0->count) {
        return 0;
    }
    void* heap_ptr = fn_0037a39c(g_0047ccc4_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    if (!fn_0037a3c4(g_0047ccc4_0->heap, 1)) {
        return 0;
    }
    Record* q = &g_0047ccc4_0->recs[g_0047ccc4_0->cur - 1];
    if (!q->list) {
        return 0;
    }
    Sub* r = &q->list[g_0047ccc4_0->k++];
    char* size = fn_00041bd0(args++);
    int x = fn_00041b4c(args++);
    char* t = fn_00041bd0(args++);
    int y = fn_00041b4c(args++);
    int z = fn_00041b4c(args++);
    float f0 = fn_00041b94(args++);
    float f1 = fn_00041b94(args++);
    float f2 = fn_00041b94(args++);
    float f3 = fn_00041b94(args++);
    r->a = size;
    r->b = t;
    r->c.i = x;
    r->d.i = y;
    r->e = z;
    r->f[0] = f0;
    r->f[1] = f1;
    r->f[2] = f2;
    r->f[3] = f3;
    return 1;
}
}

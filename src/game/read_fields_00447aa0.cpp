/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" void* fn_0037a3c4(void*, int);
union P3 {
    struct {
        int a, b, c;
    };
    int v[3];
};

struct Record {
    char* a;
    int b;
    char* c;
    char* d;
    u16 e, f;
    u8 g, heap_ptr;
    int i;
    P3 p;
};

struct Manager {
    void* heap;
    int count;
    int cur;
    Record* recs;
};

extern Manager* g_00447aa0_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_00447aa0(Value* args, int argc) {
    if (!g_00447aa0_0->recs) {
        return 0;
    }
    if (!g_00447aa0_0->count) {
        return 0;
    }
    if (!fn_0037a3c4(g_00447aa0_0->heap, 1)) {
        return 0;
    }
    char* size = fn_00041bd0(args++);
    int b = fn_00041b4c(args++);
    int g = fn_00041b4c(args++);
    char* c = fn_00041bd0(args++);
    char* d = fn_00041bd0(args++);
    int e = fn_00041b4c(args++);
    int f = fn_00041b4c(args++);
    int heap_ptr = fn_00041b4c(args++);
    int i = 0;
    if (argc > 8) {
        i = fn_00041b4c(args++);
    }
    P3 p = {{0, 0, 0}};
    if (argc > 11) {
        p.v[0] = fn_00041b4c(args++);
        p.v[1] = fn_00041b4c(args++);
        p.v[2] = fn_00041b4c(args++);
    }
    Record* r = &g_00447aa0_0->recs[g_00447aa0_0->cur++];
    r->a = size;
    r->b = b;
    r->g = g;
    r->c = c;
    r->d = d;
    r->e = e;
    r->f = f;
    r->heap_ptr = heap_ptr;
    r->i = i;
    r->p = p;
    return 1;
}
}

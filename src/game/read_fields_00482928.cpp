/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" struct Sub {
    int a, b, c, d, e, f;
};

struct Record {
    char pad_1[12];
    Sub* list;
};

struct Manager {
    int k;
    char pad_2[164];
    void* heap;
    int count;
    int cur;
    Record* recs;
};

extern Manager* g_00482928_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
}

extern "C" {
int fn_00482928(Value* args, int argc) {
    if (!g_00482928_0->heap) {
        return 0;
    }
    if (!g_00482928_0->recs) {
        return 0;
    }
    if (!g_00482928_0->count) {
        return 0;
    }
    void* heap_ptr = fn_0037a39c(g_00482928_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    Record* q = &g_00482928_0->recs[g_00482928_0->cur - 1];
    if (!q->list) {
        return 0;
    }
    Sub* r = &q->list[g_00482928_0->k++];
    r->b = 0;
    r->c = 0;
    r->d = 0;
    r->e = 0;
    r->a = 0;
    r->f = 0;
    r->a = fn_00041b4c(args++);
    r->e = fn_00041b4c(args++);
    r->b = fn_00041b4c(args++);
    r->c = fn_00041b4c(args++);
    r->d = fn_00041b4c(args++);
    if (argc > 5) {
        r->f = fn_00041b4c(args++);
    }
    return 1;
}
}

/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" struct It {
    char pad_1[104];
};

struct Manager {
    It* ca;
    int* cn;
    int* ck;
    void* heap;
    int* count;
    int* k;
    It** a;
};

extern Manager* g_00470194_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_00470194(Value* args) {
    Manager* m = g_00470194_0;
    if (!m) {
        return 0;
    }
    if (!m->heap) {
        return 0;
    }
    if (!m->count) {
        return 0;
    }
    if (!m->k) {
        return 0;
    }
    if (!m->a) {
        return 0;
    }
    u32 i = fn_00041b4c(args++);
    int count = fn_00041b4c(args++);
    if (count <= 0) {
        return 0;
    }
    if (i >= 18) {
        return 0;
    }
    void* heap_ptr = fn_0037a39c(m->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    u32 size = count * sizeof(It);
    m->a[i] = (It*)fn_00031c3c(heap_ptr, size, 16, 0);
    if (!m->a[i]) {
        return 0;
    }
    fn_00bc2f30(m->a[i], 0, size);
    m->count[i] = count;
    m->k[i] = 0;
    m->ca = m->a[i];
    m->cn = &m->count[i];
    m->ck = &m->k[i];
    return 1;
}
}

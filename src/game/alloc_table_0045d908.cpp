/* Script command: makes room for as many records as its value says and
   clears them. The success path forgets its return true. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    u32 w[2];
};

struct Manager {
    void* heap;
    u32 p[2];
    Record* list;
    short count, cur;
};

extern Manager* g_0045d908_0;

extern "C" {
int fn_00041b4c(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" bool fn_0045d908(Value* args) {
    if (g_0045d908_0->heap == 0) {
        return 0;
    }
    void* heap_ptr = fn_0037a39c(g_0045d908_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    int count = fn_00041b4c(args);
    u32 size = count * sizeof(Record);
    g_0045d908_0->list = (Record*)fn_00031c3c(heap_ptr, size, 16, 0);
    fn_00bc2f30(g_0045d908_0->list, 0, size);
    g_0045d908_0->cur = 0;
    g_0045d908_0->count = count;
}

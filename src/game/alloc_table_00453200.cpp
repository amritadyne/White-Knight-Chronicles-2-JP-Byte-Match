/* Script command: makes room for as many records as its value says and
   clears them. The success path forgets its return true. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char b[12];
};

enum State { STATE_LIST = 29 };

struct Manager {
    State state;
    void* heap;
    char pad_1[84];
    Record* list;
    int count;
    int cur;
};

extern Manager* g_00453200_0;

extern "C" {
int fn_00041b4c(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
bool fn_00453200(Value* args) {
    if (!g_00453200_0->heap) {
        return 0;
    }
    void* heap_ptr = fn_0037a39c(g_00453200_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    int count = fn_00041b4c(args);
    u32 size = count * sizeof(Record);
    g_00453200_0->list = (Record*)fn_00031c3c(heap_ptr, size, 16, 0);
    fn_00bc2f30(g_00453200_0->list, 0, size);
    g_00453200_0->count = count;
    g_00453200_0->cur = 0;
    g_00453200_0->state = STATE_LIST;
}
}

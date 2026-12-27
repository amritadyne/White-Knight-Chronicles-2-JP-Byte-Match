/* Makes room for a table of records and points the cursor at its start. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char b[244];
};

struct Manager {
    Record* list;
    void* heap;
    Record* cur;
};

extern Manager* A;

extern "C" {
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" void fn_0049c258(Value*, u16 k) {
    void* heap_ptr = fn_0037a39c(A->heap, 0);
    if (!heap_ptr) {
        return;
    }
    u32 size = k * sizeof(Record);
    A->list = (Record*)fn_00031c3c(heap_ptr, size, 16, 0);
    fn_00bc2f30(A->list, 0, size);
    A->cur = A->list;
}

/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" int fn_0003f3ec(char*, char*);
struct Sub {
    int a, z;
    char* size;
    int id;
};

struct Record {
    char pad_1[16];
    Sub* list;
};

struct Manager {
    int k;
    char pad_2[20];
    void* ok;
    int count;
    int cur;
    Record* recs;
};

extern Manager* g_004933d4_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_004933d4(Value* args) {
    if (!g_004933d4_0->recs) {
        return 0;
    }
    if (!g_004933d4_0->count) {
        return 0;
    }
    if (!g_004933d4_0->ok) {
        return 0;
    }
    int x = fn_00041b4c(args++);
    char* size = fn_00041bd0(args++);
    char* t = fn_00041bd0(args);
    Sub* p = &g_004933d4_0->recs[g_004933d4_0->cur - 1].list[g_004933d4_0->k++];
    p->a = x;
    p->size = size;
    p->id = fn_0003f3ec(t, t);
    return 1;
}
}

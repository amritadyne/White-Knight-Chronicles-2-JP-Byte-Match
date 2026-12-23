/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

union Any {
    int i;
    char c[4];
};

struct Record {
    int a;
    int b;
    int c;
    Any d;
};

struct Manager {
    char pad_1[2908];
    Record* recs;
    char pad_2[2];
    u16 cur;
};

extern Manager* g_00428364_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
bool fn_00428364(Value* args, int argc) {
    Record* r = &g_00428364_0->recs[g_00428364_0->cur];
    if (argc > 0) {
        *(int*)&r->a = fn_00041b4c(args++);
    }
    if (argc > 1) {
        *(int*)&r->b = fn_00041b4c(args++);
    }
    if (argc > 2) {
        *(int*)&r->c = fn_00041b4c(args++);
    }
    if (argc > 3) {
        r->d.i = fn_00041b4c(args);
    }
    return 1;
}
}

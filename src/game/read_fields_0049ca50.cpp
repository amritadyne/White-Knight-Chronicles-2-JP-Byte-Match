/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    int x;
    int args[8];
    int b[8];
};

struct Manager {
    char pad_1[16];
    Record* r;
    char pad_2[4];
    int cur;
};

extern Manager* g_0049ca50_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
bool fn_0049ca50(Value* args) {
    int x = fn_00041b4c(args++);
    int y = fn_00041b4c(args);
    int i = g_0049ca50_0->cur;
    Record* r = g_0049ca50_0->r;
    r->args[i] = x;
    r->b[i] = y;
    g_0049ca50_0->cur = i + 1;
    return 1;
}
}

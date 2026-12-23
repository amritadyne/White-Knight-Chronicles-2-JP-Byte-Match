/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" int fn_0003f3ec(char*, char*);
struct Tab {
    int z;
    int args[20], b[20], c[20];
};

struct Manager {
    char pad_1[8];
    Tab* t;
    char pad_2[2];
    u16 cur;
};

extern Manager* g_0049c360_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
bool fn_0049c360(Value* args) {
    char* size = fn_00041bd0(args++);
    int x = fn_00041b4c(args++);
    char* t = fn_00041bd0(args);
    if (size) {
        g_0049c360_0->t->args[g_0049c360_0->cur] = fn_0003f3ec(size, size);
    }
    g_0049c360_0->t->b[g_0049c360_0->cur] = x;
    if (t) {
        g_0049c360_0->t->c[g_0049c360_0->cur] = fn_0003f3ec(t, t);
    }
    g_0049c360_0->cur++;
    return 1;
}
}

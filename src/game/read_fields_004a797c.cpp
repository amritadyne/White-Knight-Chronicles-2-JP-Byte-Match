/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Sub {
    int a, b, c;
};

struct Record {
    char pad_1[52];
    Sub* list;
};

struct Manager {
    char pad_2[12];
    Record* recs;
    char pad_3[4];
    int cur;
    int k;
};

extern Manager* g_004a797c_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_004a797c(Value* args, int argc) {
    if (argc < 3) {
        return 0;
    }
    Sub* size = &g_004a797c_0->recs[g_004a797c_0->cur].list[g_004a797c_0->k];
    if (!size) {
        return 0;
    }
    size->a = fn_00041b4c(args++);
    size->b = fn_00041b4c(args++);
    size->c = fn_00041b4c(args);
    g_004a797c_0->k++;
    return 1;
}
}

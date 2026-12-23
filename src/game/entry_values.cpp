// Passes on the values of the entries that have an id.
#include "wkc2.h"

struct entry_target {
    char pad_0[120];
    void* target;
};

extern "C" {

extern entry_target* g_entry_target;
void fn_0001c6e0(void*, int, float);

struct entry_002113ec {
    char pad_0[4];
    int f_4;
    char pad_1[12];
    int f_20;
    char pad_2[120];
};

void fn_002113ec(entry_002113ec* entries, int id, float x) {
    void* target = g_entry_target->target;
    for (int i = 0; i < 32; i++) {
        if (entries[i].f_4 == id) fn_0001c6e0(target, entries[i].f_20, x);
    }
}

struct entry_00211494 {
    char pad_0[20];
    int f_20;
    char pad_1[104];
    int f_128;
    char pad_2[12];
};

void fn_00211494(entry_00211494* entries, int id, float x) {
    void* target = g_entry_target->target;
    for (int i = 0; i < 32; i++) {
        if (entries[i].f_128 == id) fn_0001c6e0(target, entries[i].f_20, x);
    }
}

}

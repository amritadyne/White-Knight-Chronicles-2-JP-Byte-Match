// Searches of short lists, and a bounded string length.
#include "wkc2.h"

struct id_group {
    u32 count;
    u32* ids;
    char pad_8[16];
};

struct id_groups {
    char pad_0[16];
    id_group groups[8];
};

struct id_list {
    u32 id;
    u32 count;
    u32* values;
};

struct id_lists {
    char pad_0[60];
    u32 count;
    id_list* lists;
};

struct name_source {
    char pad_0[284];
    char* f_11c;
};

struct name_holder {
    char pad_0[32];
    name_source* f_20;
};

struct name_root {
    name_holder* f_0;
};

extern "C" {

void** fn_00bc8700(void*, int, int);
extern name_root g_00841910_0;
extern char g_00841910_1[];

// strnlen
u32 fn_001314a8(const char* s, u32 n) {
    u32 i;
    for (i = 0; i < n && s[i]; i++) {
    }
    return i;
}

// the group that holds an id, or n
u32 fn_002aef74(id_groups* s, u32 n, u32 id) {
    for (u32 i = 0; i < n; i++) {
        u32 count = s->groups[i].count;
        u32* v = s->groups[i].ids;
        for (u32 j = 0; j < count; j++, v++) {
            if (*v == id) return i;
        }
    }
    return n;
}

// the id of the list that holds a value, or 0
u32 fn_004304e0(id_lists* s, u32 value) {
    id_list* e = s->lists;
    for (u32 i = 0; i < s->count; i++, e++) {
        u32* v = e->values;
        for (u32 j = 0; j < e->count; j++, v++) {
            if (*v == value) return e->id;
        }
    }
    return 0;
}

char* fn_00841910(int a0, int id) {
    char** t = (char**)fn_00bc8700(g_00841910_0.f_0->f_20->f_11c + 4016, id, 1);
    if (t) {
        char* s = *t;
        if (s) return s;
    }
    return g_00841910_1;
}

}

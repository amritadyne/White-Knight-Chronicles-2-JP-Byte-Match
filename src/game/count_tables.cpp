// Clears the last counters of a table.
#include "wkc2.h"

extern "C" {


struct count_table_003d59d8 {
    char pad_0[17792];
    u16 v[8];
};

struct count_owner_003d59d8 {
    char pad_0[4];
    count_table_003d59d8* table;
};

int fn_003d59d8(count_owner_003d59d8* s) {
    if (!s->table) return 0;
    count_table_003d59d8* t = s->table;
    for (int i = 7; i >= 0; i--) t->v[i] = 0;
    return 1;
}

struct count_table_003d5d00 {
    char pad_0[16320];
    u16 v[16];
};

struct count_owner_003d5d00 {
    char pad_0[4];
    count_table_003d5d00* table;
};

int fn_003d5d00(count_owner_003d5d00* s) {
    if (!s->table) return 0;
    count_table_003d5d00* t = s->table;
    for (int i = 15; i >= 0; i--) t->v[i] = 0;
    return 1;
}

struct count_table_003d5ee8 {
    char pad_0[15616];
    u16 v[176];
};

struct count_owner_003d5ee8 {
    char pad_0[4];
    count_table_003d5ee8* table;
};

int fn_003d5ee8(count_owner_003d5ee8* s) {
    if (!s->table) return 0;
    count_table_003d5ee8* t = s->table;
    for (int i = 175; i >= 0; i--) t->v[i] = 0;
    return 1;
}

struct count_table_003d5f28 {
    char pad_0[15968];
    u16 v[176];
};

struct count_owner_003d5f28 {
    char pad_0[4];
    count_table_003d5f28* table;
};

int fn_003d5f28(count_owner_003d5f28* s) {
    if (!s->table) return 0;
    count_table_003d5f28* t = s->table;
    for (int i = 175; i >= 0; i--) t->v[i] = 0;
    return 1;
}

}

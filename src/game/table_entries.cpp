// Copies out a table's entry, or the default one.
#include "wkc2.h"

struct table_entry {
    u32 a, b, c, d, e, f;
};

extern "C" {

static __attribute__((noinline)) void* stub_005a28fc(void) { void* r; __asm__ volatile ("" : "=r"(r)); return r; }
table_entry* fn_00426dcc(void*);
table_entry* fn_00426dac(void*);
table_entry* fn_00426dbc(void*);
table_entry* fn_00426da4(void*);

struct tables_005a4e38 {
    char pad_0[364];
    table_entry none;
};
extern tables_005a4e38 g_005a4e38_tables;

int fn_005a4e38(int a, table_entry* out) {
    table_entry* e = fn_00426dcc(stub_005a28fc());
    if (e) {
        *out = *e;
        return 1;
    }
    table_entry none = g_005a4e38_tables.none;
    *out = none;
    return 1;
}

struct tables_005a4f10 {
    char pad_0[388];
    table_entry none;
};
extern tables_005a4f10 g_005a4f10_tables;

int fn_005a4f10(int a, table_entry* out) {
    table_entry* e = fn_00426dac(stub_005a28fc());
    if (e) {
        *out = *e;
        return 1;
    }
    table_entry none = g_005a4f10_tables.none;
    *out = none;
    return 1;
}

struct tables_005a4fe8 {
    char pad_0[412];
    table_entry none;
};
extern tables_005a4fe8 g_005a4fe8_tables;

int fn_005a4fe8(int a, table_entry* out) {
    table_entry* e = fn_00426dbc(stub_005a28fc());
    if (e) {
        *out = *e;
        return 1;
    }
    table_entry none = g_005a4fe8_tables.none;
    *out = none;
    return 1;
}

struct tables_005a50c0 {
    char pad_0[436];
    table_entry none;
};
extern tables_005a50c0 g_005a50c0_tables;

int fn_005a50c0(int a, table_entry* out) {
    table_entry* e = fn_00426da4(stub_005a28fc());
    if (e) {
        *out = *e;
        return 1;
    }
    table_entry none = g_005a50c0_tables.none;
    *out = none;
    return 1;
}

}

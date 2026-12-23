// Sends a menu item its new state.
#include "wkc2.h"

struct menu_item {
    u32 f_0;
    void* f_4;
};

extern "C" {

menu_item* fn_00043548(void*, int);
u32* fn_00043620(void*, void*);
void fn_000436f8(void*, void*);
int fn_0004369c(void*, void*, int);


struct item_owner_005f1c90 {
    char pad_0[8];
    char items[4432];
    u32 last;
};

int fn_005f1c90(item_owner_005f1c90* s, int id, void* key, int n) {
    menu_item* item = fn_00043548(s->items, id);
    if (item && item->f_4) {
        if (key) {
            u32* v = fn_00043620(s->items, key);
            if (v) s->last = *v;
        }
        fn_000436f8(s->items, item->f_4);
        fn_0004369c(s->items, item->f_4, n);
    }
    return 1;
}

struct item_owner_0069e8a8 {
    char pad_0[272];
    char items[4104];
    u32 last;
};

int fn_0069e8a8(item_owner_0069e8a8* s, int id, void* key, int n) {
    menu_item* item = fn_00043548(s->items, id);
    if (item && item->f_4) {
        if (key) {
            u32* v = fn_00043620(s->items, key);
            if (v) s->last = *v;
        }
        fn_000436f8(s->items, item->f_4);
        fn_0004369c(s->items, item->f_4, n);
    }
    return 1;
}

struct item_owner_007e84cc {
    char pad_0[272];
    char items[4220];
    u32 last;
};

int fn_007e84cc(item_owner_007e84cc* s, int id, void* key, int n) {
    menu_item* item = fn_00043548(s->items, id);
    if (item && item->f_4) {
        if (key) {
            u32* v = fn_00043620(s->items, key);
            if (v) s->last = *v;
        }
        fn_000436f8(s->items, item->f_4);
        fn_0004369c(s->items, item->f_4, n);
    }
    return 1;
}

struct item_owner_00803ae8 {
    char pad_0[280];
    char items[4080];
    u32 last;
};

int fn_00803ae8(item_owner_00803ae8* s, int id, void* key, int n) {
    menu_item* item = fn_00043548(s->items, id);
    if (item && item->f_4) {
        if (key) {
            u32* v = fn_00043620(s->items, key);
            if (v) s->last = *v;
        }
        fn_000436f8(s->items, item->f_4);
        fn_0004369c(s->items, item->f_4, n);
    }
    return 1;
}

struct item_owner_0080d4a4 {
    char pad_0[272];
    char items[4096];
    u32 last;
};

int fn_0080d4a4(item_owner_0080d4a4* s, int id, void* key, int n) {
    menu_item* item = fn_00043548(s->items, id);
    if (item && item->f_4) {
        if (key) {
            u32* v = fn_00043620(s->items, key);
            if (v) s->last = *v;
        }
        fn_000436f8(s->items, item->f_4);
        fn_0004369c(s->items, item->f_4, n);
    }
    return 1;
}

struct item_owner_0081893c {
    char pad_0[280];
    char items[4136];
    u32 last;
};

int fn_0081893c(item_owner_0081893c* s, int id, void* key, int n) {
    menu_item* item = fn_00043548(s->items, id);
    if (item && item->f_4) {
        if (key) {
            u32* v = fn_00043620(s->items, key);
            if (v) s->last = *v;
        }
        fn_000436f8(s->items, item->f_4);
        fn_0004369c(s->items, item->f_4, n);
    }
    return 1;
}

}

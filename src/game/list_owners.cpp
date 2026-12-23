// Sends a menu item its new state.
#include "wkc2.h"

struct menu_item {
    u32 f_0;
    void* f_4;
};

extern "C" {

menu_item* fn_00bc8a10(void*, int);
u32* fn_00bc8b10(void*, void*);
void fn_00bc8a90(void*, void*);
int fn_00bc80e0(void*, void*, int);


struct list_owner_00834d08 {
    char pad_0[272];
    char items[4036];
    u32 last;
};

int fn_00834d08(list_owner_00834d08* s, int id, void* key, int n) {
    menu_item* item = fn_00bc8a10(s->items, id);
    if (item && item->f_4) {
        if (key) {
            u32* v = fn_00bc8b10(s->items, key);
            if (v) s->last = *v;
        }
        fn_00bc8a90(s->items, item->f_4);
        fn_00bc80e0(s->items, item->f_4, n);
    }
    return 1;
}

struct list_owner_0083feb8 {
    char pad_0[304];
    char items[4072];
    u32 last;
};

int fn_0083feb8(list_owner_0083feb8* s, int id, void* key, int n) {
    menu_item* item = fn_00bc8a10(s->items, id);
    if (item && item->f_4) {
        if (key) {
            u32* v = fn_00bc8b10(s->items, key);
            if (v) s->last = *v;
        }
        fn_00bc8a90(s->items, item->f_4);
        fn_00bc80e0(s->items, item->f_4, n);
    }
    return 1;
}

struct list_owner_008a2b18 {
    char pad_0[272];
    char items[10760];
    u32 last;
};

int fn_008a2b18(list_owner_008a2b18* s, int id, void* key, int n) {
    menu_item* item = fn_00bc8a10(s->items, id);
    if (item && item->f_4) {
        if (key) {
            u32* v = fn_00bc8b10(s->items, key);
            if (v) s->last = *v;
        }
        fn_00bc8a90(s->items, item->f_4);
        fn_00bc80e0(s->items, item->f_4, n);
    }
    return 1;
}

struct list_owner_008ae508 {
    char pad_0[280];
    char items[4100];
    u32 last;
};

int fn_008ae508(list_owner_008ae508* s, int id, void* key, int n) {
    menu_item* item = fn_00bc8a10(s->items, id);
    if (item && item->f_4) {
        if (key) {
            u32* v = fn_00bc8b10(s->items, key);
            if (v) s->last = *v;
        }
        fn_00bc8a90(s->items, item->f_4);
        fn_00bc80e0(s->items, item->f_4, n);
    }
    return 1;
}

struct list_owner_008dbfa4 {
    char pad_0[368];
    char items[4016];
    u32 last;
};

int fn_008dbfa4(list_owner_008dbfa4* s, int id, void* key, int n) {
    menu_item* item = fn_00bc8a10(s->items, id);
    if (item && item->f_4) {
        if (key) {
            u32* v = fn_00bc8b10(s->items, key);
            if (v) s->last = *v;
        }
        fn_00bc8a90(s->items, item->f_4);
        fn_00bc80e0(s->items, item->f_4, n);
    }
    return 1;
}

struct list_owner_008df6e4 {
    char pad_0[272];
    char items[4084];
    u32 last;
};

int fn_008df6e4(list_owner_008df6e4* s, int id, void* key, int n) {
    menu_item* item = fn_00bc8a10(s->items, id);
    if (item && item->f_4) {
        if (key) {
            u32* v = fn_00bc8b10(s->items, key);
            if (v) s->last = *v;
        }
        fn_00bc8a90(s->items, item->f_4);
        fn_00bc80e0(s->items, item->f_4, n);
    }
    return 1;
}

struct list_owner_00928e4c {
    char pad_0[272];
    char items[4024];
    u32 last;
};

int fn_00928e4c(list_owner_00928e4c* s, int id, void* key, int n) {
    menu_item* item = fn_00bc8a10(s->items, id);
    if (item && item->f_4) {
        if (key) {
            u32* v = fn_00bc8b10(s->items, key);
            if (v) s->last = *v;
        }
        fn_00bc8a90(s->items, item->f_4);
        fn_00bc80e0(s->items, item->f_4, n);
    }
    return 1;
}

struct list_owner_0092d098 {
    char pad_0[272];
    char items[4032];
    u32 last;
};

int fn_0092d098(list_owner_0092d098* s, int id, void* key, int n) {
    menu_item* item = fn_00bc8a10(s->items, id);
    if (item && item->f_4) {
        if (key) {
            u32* v = fn_00bc8b10(s->items, key);
            if (v) s->last = *v;
        }
        fn_00bc8a90(s->items, item->f_4);
        fn_00bc80e0(s->items, item->f_4, n);
    }
    return 1;
}

}

// The text of an entry, or the default one.
#include "wkc2.h"

struct text_entry {
    const char* text;
};

extern "C" {

text_entry* fn_00033138(void*, int, int);

struct text_owner_005edb98 {
    char pad_0[4016];
    char table[4];
};

extern const char g_text_005edb98[];

const char* fn_005edb98(text_owner_005edb98* s, int id) {
    text_entry* e = fn_00033138(s->table, id, 1);
    if (e && e->text) return e->text;
    return g_text_005edb98;
}

struct text_owner_00639e9c {
    char pad_0[48];
    char table[4];
};

extern const char g_text_00639e9c[];

const char* fn_00639e9c(text_owner_00639e9c* s, int id) {
    text_entry* e = fn_00033138(s->table, id, 1);
    if (e && e->text) return e->text;
    return g_text_00639e9c;
}

struct text_owner_006ae4f0 {
    char pad_0[14256];
    char table[4];
};

extern const char g_text_006ae4f0[];

const char* fn_006ae4f0(text_owner_006ae4f0* s, int id) {
    text_entry* e = fn_00033138(s->table, id, 1);
    if (e && e->text) return e->text;
    return g_text_006ae4f0;
}

}

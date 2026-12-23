// Looks a text up by id: an empty text if there is none.
#include "wkc2.h"

extern "C" {

char** fn_00bc8700(void*, int, int);
extern char g_empty_text[];


struct texts_0083f810 {
    char pad_0[4468];
    char map[4];
};

char* fn_0083f810(texts_0083f810* s, int id) {
    char** t = fn_00bc8700(s->map, id, 1);
    if (t && *t) return *t;
    return g_empty_text;
}

struct texts_008c0f00 {
    char pad_0[4292];
    char map[4];
};

char* fn_008c0f00(texts_008c0f00* s, int id) {
    char** t = fn_00bc8700(s->map, id, 1);
    if (t && *t) return *t;
    return g_empty_text;
}

struct texts_008df030 {
    char pad_0[4288];
    char map[4];
};

char* fn_008df030(texts_008df030* s, int id) {
    char** t = fn_00bc8700(s->map, id, 1);
    if (t && *t) return *t;
    return g_empty_text;
}

struct texts_008f5b1c {
    char pad_0[8364];
    char map[4];
};

char* fn_008f5b1c(texts_008f5b1c* s, int id) {
    char** t = fn_00bc8700(s->map, id, 1);
    if (t && *t) return *t;
    return g_empty_text;
}

}

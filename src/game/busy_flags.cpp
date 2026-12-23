// Says whether an object is busy: its own flags or its owner's.
#include "wkc2.h"

extern "C" {

u8 fn_006abce0(void*);

struct busy_006a923c {
    char pad_0[36];
    void* owner;
    char pad_1[102];
    u8 f_142;
    char pad_2[4];
    u8 f_147;
};

int fn_006a923c(busy_006a923c* s, bool* busy) {
    if (s->f_142 != 0) *busy = true; else if (s->f_147 != 0) *busy = true;
    if (fn_006abce0(s->owner) != 0) *busy = true;
    return 1;
}

struct busy_006ea908 {
    char pad_0[36];
    void* owner;
    char pad_1[660];
    u8 f_700;
    char pad_2[0];
    u8 f_701;
};

int fn_006ea908(busy_006ea908* s, bool* busy) {
    if (s->f_700 != 0) *busy = true; else if (s->f_701 != 0) *busy = true;
    if (fn_006abce0(s->owner) != 0) *busy = true;
    return 1;
}

struct busy_006ee1ac {
    char pad_0[44];
    void* owner;
    char pad_1[1987];
    u8 f_2035;
    char pad_2[2];
    u8 f_2038;
};

int fn_006ee1ac(busy_006ee1ac* s, bool* busy) {
    if (s->f_2038 != 0) *busy = true; else if (s->f_2035 != 0) *busy = true;
    if (fn_006abce0(s->owner) != 0) *busy = true;
    return 1;
}

struct busy_007031f0 {
    char pad_0[36];
    void* owner;
    char pad_1[187];
    u8 f_227;
    char pad_2[0];
    u8 f_228;
};

int fn_007031f0(busy_007031f0* s, bool* busy) {
    if (s->f_227 != 0) *busy = true; else if (s->f_228 != 0) *busy = true;
    if (fn_006abce0(s->owner) != 0) *busy = true;
    return 1;
}

}

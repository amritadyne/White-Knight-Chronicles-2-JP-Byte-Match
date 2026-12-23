// Copies a pair of values from another object and marks it as set.
#include "wkc2.h"

extern "C" {



struct pair_source_007aa5c4 {
    char pad_0[204];
    u32 v[2];
};

struct pair_owner_007aa5c4 {
    char pad_0[40];
    pair_source_007aa5c4* source;
    char pad_1[164];
    u32 v[2];
    u8 is_set;
};

void fn_007aa5c4(pair_owner_007aa5c4* s) {
    s->is_set = 1;
    u32* to = s->v;
    const u32* from = s->source->v;
    *to++ = *from++;
    *to = *from;
}

struct pair_source_007c2410 {
    char pad_0[280];
    u32 v[2];
};

struct pair_owner_007c2410 {
    char pad_0[48];
    pair_source_007c2410* source;
    char pad_1[232];
    u32 v[2];
    char pad_2[2644];
    u8 is_set;
};

void fn_007c2410(pair_owner_007c2410* s) {
    s->is_set = 1;
    u32* to = s->v;
    const u32* from = s->source->v;
    *to++ = *from++;
    *to = *from;
}

}

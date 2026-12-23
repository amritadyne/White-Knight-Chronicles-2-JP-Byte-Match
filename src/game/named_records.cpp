// Records that end in a name, made empty.
#include "wkc2.h"

template <int WORDS> struct named_record {
    u32 words[WORDS];
    char name[8];

    void clear() {
        __builtin_memset(words, 0, sizeof(words));
        __builtin_strcpy(name, "");
    }
};

template <int WORDS> struct record_owner {
    u32 f_0;
    named_record<WORDS> record;
};

extern "C" {

void fn_003e4ab4(record_owner<5>* a0) {
    a0->record.clear();
}

void fn_003e4ad8(record_owner<13>* a0) {
    a0->record.clear();
}

void fn_003e4b1c(record_owner<13>* a0) {
    a0->record.clear();
}

}

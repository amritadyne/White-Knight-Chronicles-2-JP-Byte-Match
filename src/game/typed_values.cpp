// The value of an object of one type.
#include "wkc2.h"

struct typed_data {
    u8 off;
    char pad_1[23];
    short value;
};

struct typed_object {
    typed_data* data;
};

extern "C" {

static int __attribute__((noinline)) stub_0059a0f4(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

float fn_0059a580(typed_object* s) {
    typed_data* data = s->data;
    if (data->off) return 0.0f;
    if (stub_0059a0f4(s) != (int)0x11970cc9) return 3.0f;
    return data->value;
}

float fn_0059a888(typed_object* s) {
    typed_data* data = s->data;
    if (data->off) return 0.0f;
    if (stub_0059a0f4(s) != (int)0x02fcf95b) return 3.0f;
    return data->value;
}

}

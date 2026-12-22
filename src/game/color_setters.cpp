// Setters for the pairs of colours of a drawing state: four components read
// one by one (0 to 255) and stored twice as 0 to 1.
#include "wkc2.h"

struct color_arg {
    u32 a;
    u32 b;
};

// Written through x to w and read through v: GCC then keeps it in memory.
struct color {
    union {
        struct {
            float x, y, z, w;
        };
        float v[4];
    };
    color() {}
    color(float a, float b, float c, float d) : x(a), y(b), z(c), w(d) {}
};

static inline color normalized(const color& c) {
    return color(c.v[0] / 255.0f, c.v[1] / 255.0f, c.v[2] / 255.0f, c.v[3] / 255.0f);
}

extern "C" {

float fn_0003fa18(color_arg*);
static void* __attribute__((noinline)) stub_004e11c4() {
    void* r;
    __asm__ volatile ("" : "=r"(r));
    return r;
}

static inline void read_color(color& c, color_arg* a) {
    c.x = fn_0003fa18(a++);
    c.y = fn_0003fa18(a++);
    c.z = fn_0003fa18(a++);
    c.w = fn_0003fa18(a++);
}

#define COLOR_SETTER(name, first, second)                                      \
    int name(color_arg* args) {                                                \
        color c;                                                               \
        read_color(c, args);                                                   \
        char* state = (char*)stub_004e11c4();                                  \
        *(color*)(state + first) = normalized(c);                              \
        *(color*)(state + second) = normalized(c);                             \
        return 1;                                                              \
    }

COLOR_SETTER(fn_004f2c14, 3700, 4772)
COLOR_SETTER(fn_004f2e54, 3476, 6372)
COLOR_SETTER(fn_004f2f58, 3972, 5972)
COLOR_SETTER(fn_004f305c, 932, 5892)
COLOR_SETTER(fn_004f33dc, 4388, 5940)
COLOR_SETTER(fn_004f35b4, 4372, 4756)
COLOR_SETTER(fn_004f36b8, 3956, 5956)
COLOR_SETTER(fn_004f3890, 4356, 4676)
COLOR_SETTER(fn_004f3994, 948, 5908)

}

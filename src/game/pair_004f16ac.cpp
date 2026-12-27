#include "wkc2.h"
struct Tm { char p[16]; float step; }; extern "C" Tm* g_004f16ac_0;


struct script_value {
    int type;
    int value;
};
struct Color {
    float r, g, b, a;
};
struct Screen;
struct Layer {
    char data[384];
};
struct Layers {
    char pad_0[3540];
    Layer second;
    char pad_1[2080];
    Layer first;
};
extern "C" {
float fn_0003fa18(script_value*);
int fn_0003f9e4(script_value*);
void fn_00524730(Screen*, Layer*, Layer*, Color*, int, int, int, float, float);
static __attribute__((noinline)) Screen* stub_004e113c() { Screen* r; __asm__ volatile ("" : "=r"(r)); return r; }
static __attribute__((noinline)) Layers* stub_004e11c4() { Layers* r; __asm__ volatile ("" : "=r"(r)); return r; }
int fn_004f16ac(script_value* v) {
    Color c;
    c.r = fn_0003fa18(v++);
    c.g = fn_0003fa18(v++);
    c.b = fn_0003fa18(v++);
    c.a = fn_0003fa18(v++);
    int frames = fn_0003f9e4(v);
    Screen* screen = stub_004e113c();
    Layers* layers = stub_004e11c4();
    c.r /= 255.0f;
    c.g /= 255.0f;
    c.b /= 255.0f;
    c.a /= 255.0f;
    fn_00524730(screen, &layers->first, &layers->first, &c, 0, 4, 0, frames * g_004f16ac_0->step, frames * g_004f16ac_0->step);
    fn_00524730(screen, &layers->second, &layers->second, &c, 0, 4, 0, frames * g_004f16ac_0->step, frames * g_004f16ac_0->step);
    return 1;
}
}


#include "wkc2.h"


struct script_value {
    int type;
    int value;
};
struct Color {
    float r, g, b, a;
};
struct Screen;
struct L1;
struct Layer {
    char data[384];
};
struct L1 { char d[32]; }; struct Layers { char p[4196]; L1 a[10]; L1 b[10]; };
extern "C" {
float fn_0003fa18(script_value*);
int fn_0003f9e4(script_value*);
void fn_00524730(Screen*, L1*, L1*, Color*, int, int, int, float, float);
static __attribute__((noinline)) Screen* stub_004e113c() { Screen* r; __asm__ volatile ("" : "=r"(r)); return r; }
static __attribute__((noinline)) Layers* stub_004e11c4() { Layers* r; __asm__ volatile ("" : "=r"(r)); return r; }
int fn_004f1318(script_value* v) {
    Color c;
    int k = fn_0003f9e4(v++);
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
    fn_00524730(screen, &layers->a[k], &layers->a[k], &c, 0, 4, 0, frames * 0.0333333351f, frames * 0.0333333351f);
    fn_00524730(screen, &layers->b[k], &layers->b[k], &c, 0, 4, 0, frames * 0.0333333351f, frames * 0.0333333351f);
    return 1;
}
}


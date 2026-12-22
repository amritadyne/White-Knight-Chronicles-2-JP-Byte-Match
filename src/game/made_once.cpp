// Objects made ready the first time they are asked for: the guard byte is set
// by hand, the constructor does nothing else.
#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_004105f8(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static int __attribute__((noinline)) stub_004106b4(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static int __attribute__((noinline)) stub_00410770(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static int __attribute__((noinline)) stub_0041082c(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern char g_00410658_0[];
extern char g_00410714_0[];
extern char g_004107d0_0[];
extern char g_00410a10_0[];

void* fn_00410658(void* a0) {
    u8* made = (u8*)&g_00410658_0 + 256;
    void* object = (char*)&g_00410658_0 + 272;
    if (!*made) *made = 1;
    stub_004105f8(a0, object);
    return object;
}

void* fn_00410714(void* a0) {
    u8* made = (u8*)&g_00410714_0 + 288;
    void* object = (char*)&g_00410714_0 + 304;
    if (!*made) *made = 1;
    stub_004106b4(a0, object);
    return object;
}

void* fn_004107d0(void* a0) {
    u8* made = (u8*)&g_004107d0_0 + 320;
    void* object = (char*)&g_004107d0_0 + 336;
    if (!*made) *made = 1;
    stub_00410770(a0, object);
    return object;
}

void* fn_00410a10(void* a0) {
    u8* made = (u8*)&g_00410a10_0 + 352;
    void* object = (char*)&g_00410a10_0 + 368;
    if (!*made) *made = 1;
    stub_0041082c(a0, object);
    return object;
}

static int __attribute__((noinline)) stub_00410238(void* p0, void* p1, void* p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
static int __attribute__((noinline)) stub_00410328(void* p0, void* p1, void* p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
static int __attribute__((noinline)) stub_00410418(void* p0, void* p1, void* p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
static int __attribute__((noinline)) stub_00410508(void* p0, void* p1, void* p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
extern char g_004102c8_0[];
extern char g_004103b8_0[];
extern char g_004104a8_0[];
extern char g_00410598_0[];

void* fn_004102c8(void* a0, void* a1) {
    u8* made = (u8*)&g_004102c8_0 + 128;
    void* object = (char*)&g_004102c8_0 + 144;
    if (!*made) *made = 1;
    stub_00410238(a0, a1, object);
    return object;
}

void* fn_004103b8(void* a0, void* a1) {
    u8* made = (u8*)&g_004103b8_0 + 160;
    void* object = (char*)&g_004103b8_0 + 176;
    if (!*made) *made = 1;
    stub_00410328(a0, a1, object);
    return object;
}

void* fn_004104a8(void* a0, void* a1) {
    u8* made = (u8*)&g_004104a8_0 + 192;
    void* object = (char*)&g_004104a8_0 + 208;
    if (!*made) *made = 1;
    stub_00410418(a0, a1, object);
    return object;
}

void* fn_00410598(void* a0, void* a1) {
    u8* made = (u8*)&g_00410598_0 + 224;
    void* object = (char*)&g_00410598_0 + 240;
    if (!*made) *made = 1;
    stub_00410508(a0, a1, object);
    return object;
}

}

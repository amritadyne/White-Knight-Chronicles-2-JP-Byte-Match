#include "wkc2.h"
extern "C" static void* __attribute__((noinline)) stub_00079250(void* p0, const char* p1, void* p2, void* p3, char p4, char p5) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5)); return r; }

extern "C" {
extern "C" void* fn_00079558(void* s, const char* t, void* a, void* b, char c, char d, char e) { const char* qt_ = t; if (!s || !qt_) return 0; for (; *qt_; qt_++) if (c == *qt_) { void* r = stub_00079250(s, qt_, a, b, d, e); if (r) return r; } return 0; }
}

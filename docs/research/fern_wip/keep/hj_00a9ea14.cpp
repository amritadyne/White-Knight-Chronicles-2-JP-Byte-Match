#include "wkc2.h"
static int __attribute__((noinline)) stub_00a9c3ac(int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_00a9d480(int, int) { __asm__ volatile ("" : : : "memory"); }
static void __attribute__((noinline)) stub_00a9dde4(int, int) { __asm__ volatile ("" : : : "memory"); }
static void __attribute__((noinline)) stub_00a9e92c(int, int) { __asm__ volatile ("" : : : "memory"); }
void f(int id, int x) { if (x < -128) stub_00a9e92c(id, stub_00a9c3ac(-128)); else if (x > 128) stub_00a9e92c(id, stub_00a9c3ac(128)); else stub_00a9e92c(id, stub_00a9c3ac(x)); }
// as ._Z1fii 00a9ea14

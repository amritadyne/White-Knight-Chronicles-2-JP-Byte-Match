extern "C" void stub_any();
#include "wkc2.h"
extern "C" int fn_010594c8(u32); extern "C" int fn_00bcdc40(u32); extern "C" int fn_00bcc1d0(const char*, ...);
extern char* gs __asm__("lbl_01550c28"); extern "C" { static __attribute__((noinline)) void stub_fn_00b30d64() { __asm__ volatile ("" : : : "memory"); } }
void f_00b31774() { stub_fn_00b30d64(); if (gs) { int r = fn_010594c8((u32)gs); if (r) fn_00bcc1d0("cellSpursFinalize() failed : %x\n", r); fn_00bcdc40((u32)gs); gs = 0; } }
// as ._Z10f_00b31774v 00b31774

#include "wkc2.h"
extern "C" { int fn_0105aa08(); int fn_01057a08(u16);  void fn_00adea8c(const char*, ...); }
extern "C" { u16 g_0141c664_[] = { 1, 2, 3, 0xffff }; }
void f_00ae07d8() { int r = fn_0105aa08(); if (r != 0 && r != (int)0x80012001) { fn_00adea8c("FIOS: cellSysmoduleInitialize() failed: 0x%08X\n", r); return; } for (int i = 0; g_0141c664_[i] != 0xffff; i++) { u16 k = g_0141c664_[i]; int e = fn_01057a08(k); if (e != 0 && e != (int)0x80012001) fn_00adea8c("FIOS: cellSysmoduleLoadModule(0x%04X) failed: 0x%08X\n", k, e); } }
// as ._Z10f_00ae07d8v 00ae07d8

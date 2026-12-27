extern "C" void stub_any();
#include "wkc2.h"
struct Rd_00ae5020 { virtual void v0(); virtual void v1(); virtual void v2(); virtual bool nx(int); virtual void en(); virtual void lv(); virtual int kd(); virtual int v7(); virtual int v8(); virtual int v9(); virtual int v10(); virtual int v11(); virtual int v12(); virtual int v13(); virtual const char* st(); virtual int v15(); virtual int v16(void*, int); virtual int v17(); bool rI(float*, u32, u16, u16); };
struct stub_N_00ae5020;
extern "C" { static __attribute__((noinline)) void stub_fn_00ae4e2c(void* a, u16 b) { __asm__ volatile ("" : : "r"(a), "r"(b) : "memory"); stub_any(); } }
bool Rd_00ae5020::rI(float* d, u32 n, u16 k, u16 c) { if (c < n || k != 4) { stub_fn_00ae4e2c(this, c); return false; } for (u32 i = 0; i < n; i++) v16(&d[i], 4); for (u32 i = 0; i < c - n; i++) { float x; v16(&x, 4); } return true; }
// as ._ZN11Rd_00ae50202rIEPfjtt 00ae5020

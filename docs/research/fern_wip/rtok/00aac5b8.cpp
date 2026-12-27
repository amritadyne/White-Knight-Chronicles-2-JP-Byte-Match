#include "wkc2.h"
struct Dx { int m_0; char z[596]; }; struct Gx { int a, b; Dx m_8[16]; u8 m_9608[16]; }; extern Gx g_0153abe0_; extern int g_0141c3d0_[]; extern void* g_014324a8_[]; extern const char* g_014324b0_[]; extern "C" { void fn_00ab5c10(void*, const char*, int, const char*, ...); void* memset(void*, int, unsigned long); void* fn_00aabb8c(int, const char*); }
static void __attribute__((noinline)) stub_00aac4b0(int, const char*) { __asm__ volatile ("" : : : "memory"); }
extern "C" void fn_00aabc3c(int, const char*);
void f(int d, const char* s) { const char* zz0_ = s; if (fn_00aabb8c(d, "SetDevicePrefDir")) { char b[512]; char* o = b; if (*zz0_ == '/') *o++ = *zz0_++; while (*zz0_ && *zz0_ != '/') *o++ = *zz0_++; *o = 0; fn_00aabc3c(d, b); stub_00aac4b0(d, zz0_); } }
// as ._Z1fiPKc 00aac5b8

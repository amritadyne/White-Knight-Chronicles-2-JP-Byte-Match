#include "wkc2.h"
static inline void cp(char* o, const char* s) { if (*s == '/') *o++ = *s++; while (*s && *s != '/') *o++ = *s++; *o = 0; }
extern "C" void fn_00aac4b0(int, const char*);
extern "C" { int fn_00aabb8c(int, const char*); void fn_00aabc3c(int, const char*); }
void f(int d, const char* s) { if (fn_00aabb8c(d, "SetDevicePrefDir")) { char b[512]; const char* p = s; char* o = b;  if (*p == '/') *o++ = *p++; while (*p && *p != '/') *o++ = *p++; *o = 0;  fn_00aabc3c(d, b); fn_00aac4b0(d, p); } }
// as ._Z1fiPKc 00aac5b8

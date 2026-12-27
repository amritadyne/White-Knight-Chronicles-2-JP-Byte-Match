#include "wkc2.h"
extern "C" const char* fn_00ab556c(const char*, char*, const char*, const char*) throw();
static const char d_[] = ";\n"; static const char e_[] = "\r\t ";
static inline const char* t2(const char* b, char* c) { return fn_00ab556c(b, c, d_, e_); }
static inline const char* t3(const char* b, char* c) { do { b = fn_00ab556c(b, c, d_, e_); } while (*b && !*c); return b; }
const char* f(const char* s, char* o) { return t3(s, o); }
// as ._Z1fPKcPc 00ab57b0

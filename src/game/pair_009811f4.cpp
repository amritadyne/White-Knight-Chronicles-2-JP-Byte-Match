#include "wkc2.h"
struct R { u32 z; int n; }; struct HH { ~HH() {} }; extern "C" { R* fn_00bccd50(char*); char* fn_00bccd60(char*, char*); int fn_00bc8710(const char*) throw(); int fn_00bc97a0(const char*, const char*); }
extern "C" int fn_009811f4(void*, char* b, int len) { if (!b) return 0; if (!len) return 0; HH h; R* r = fn_00bccd50(b); int n = r->n; char* e = b + 32; for (int i = 0; i != n; i++) { char* nm = fn_00bccd60(b, e); char* p = nm + fn_00bc8710(nm); p--; while (*p != '.') p--; p++; if (!fn_00bc97a0(p, "et")) return 6; e += 32; } return 2; }

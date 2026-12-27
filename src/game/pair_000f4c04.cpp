#include "wkc2.h"
struct T { u64 a, b, c; }; extern "C" u8 fn_00145830(int, void*, void*);
extern "C" u8 fn_000f4c04(int n, void* p, T t) { return fn_00145830(n - 1, p, &t); }

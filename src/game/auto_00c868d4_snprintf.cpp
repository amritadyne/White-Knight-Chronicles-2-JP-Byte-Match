#include "wkc2.h"
typedef __builtin_va_list va_list;
#define va_start(a, b) __builtin_va_start(a, b)
#define va_end(a) __builtin_va_end(a)

extern "C" {

int fn_010569e4(char*, unsigned int, const char*, va_list);
int fn_00c87090(char* a0, int a1, const char* a2, ...) {
    va_list ap;
    va_start(ap, a2);
    int r = fn_010569e4(a0, a1, a2, ap);
    va_end(ap);
    return r;
}

}

#include "wkc2.h"
typedef __builtin_va_list va_list;
#define va_start(a, b) __builtin_va_start(a, b)
#define va_end(a) __builtin_va_end(a)

extern "C" {

double fn_00bcdc30(const char*, int, int);
float fn_00c86f30(const char* a0) {
    return (float)fn_00bcdc30(a0, 0, 0);
}

}

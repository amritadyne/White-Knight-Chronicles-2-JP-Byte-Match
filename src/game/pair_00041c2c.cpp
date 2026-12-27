#include "wkc2.h"

extern "C" u8 fn_00041c2c(void* z, const char* p) { u8 h = 0; while (*p) { h = ((h << 8) + *p) % 101; p++; } return h; }

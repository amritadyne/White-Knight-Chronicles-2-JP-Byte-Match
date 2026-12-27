#include "wkc2.h"
 extern "C" u32 fn_00078448(const s8* p) { return (p[0] << 24) | ((p[1] << 16) & 0xff0000) | ((p[2] << 8) & 0xff00) | (p[3] & 0xff); }

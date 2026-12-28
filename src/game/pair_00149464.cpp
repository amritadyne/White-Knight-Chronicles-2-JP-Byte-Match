#include "wkc2.h"
static char pad_00149464[24]; extern "C" void* stub_pad_00149464() { return pad_00149464; } struct C { char d[9]; C() { d[0] = 78; d[1] = 80; d[2] = 87; d[3] = 82; d[4] = 48; d[5] = 49; d[6] = 48; d[7] = 55; d[8] = 51; } };
extern "C" {
extern "C" C* fn_00149464() { static C c; return &c; }
}

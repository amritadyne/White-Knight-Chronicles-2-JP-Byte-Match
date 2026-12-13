#include "wkc2.h"
extern "C" {
int fn_004367a4(u32 a0) { if (a0 > 32767) return (u16)((a0 - 32767) / 100) | 0x8000; return (u16)a0; }
}

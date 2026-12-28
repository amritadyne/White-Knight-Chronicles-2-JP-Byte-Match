#include "wkc2.h"

extern "C" {
extern "C" int fn_0038a3cc(int a0) { int v1; int v6; u32 v7; v1 = (int)(1); do { v6 = (int)(0); v7 = (u32)(30); for (;;) { if ((int)(FIELD(u8, (int)(a0) + (int)(v6), 592)) == (int)(v1)) { v6 = (int)(v6 + 84); break; } if (--v7 == 0) { return (int)((int)(signed char)(v1)); } v6 = (int)(v6 + 84); } v1 = (int)(v1 + 1); } while ((int)(v1) != (int)(31)); return (int)(0); } }

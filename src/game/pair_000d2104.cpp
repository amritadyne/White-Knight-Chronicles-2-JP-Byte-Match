#include "wkc2.h"

extern "C" s16 fn_000d2104(float f) { int i; if (f < 0.0f) f = f * 32768.0f - 0.5f; else f = f * 32767.0f + 0.5f; i = (int)f; if (i > 32766) return 32767; if (i < -32768) i = -32768; return i; }

#include "wkc2.h"
extern "C" int fn_002dbc34(u16* a, u16 n) { u16 w = 0; for (u16 i = 0; i < n; i++) { if (0xffff == a[i]) continue; for (u16 j = i + 1; j < n; j++) if (a[i] == a[j]) a[j] = 0xffff; a[w++] = a[i]; } return w; }

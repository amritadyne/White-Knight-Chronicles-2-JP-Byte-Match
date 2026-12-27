#include "wkc2.h"
void f(const char* s, char* d, int n) { for (n--; *s; ) { if (*s == 92 || *s == 47) { if (d && n > 0) { *d++ = *s++; n--; } while (*s == 92 || *s == 47) s++; } else if (*s == 46 && s[1] == 47) { s += 2; while (*s == 92 || *s == 47) s++; } else if (*s == 46 && s[1] == 46 && s[2] == 47) { if (d && n > 0) { *d++ = *s; n--; } s++; if (d && n > 0) { *d++ = *s; n--; } s++; if (d && n > 0) { *d++ = *s; n--; } s++; while (*s == 92 || *s == 47) s++; } else { if (d && n > 0) { *d++ = *s; n--; } s++; } } if (d) *d = 0; }
// as ._Z1fPKcPci 00ab5204

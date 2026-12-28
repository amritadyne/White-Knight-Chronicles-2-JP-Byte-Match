#include "wkc2.h"
static inline void pu(const char*& s, char*& d, int& n) { if (d && n > 0) { *d++ = *s++; n--; } }
static inline void sk(const char*& s) { while (*s == 92 || *s == 47) s++; }
void f(const char* s, char* d, int n) { n--; while (*s) { if (*s == 92 || *s == 47) { if (d && n > 0) { *d++ = *s++; n--; }  while (*s == 92 || *s == 47) s++; continue; } if (*s == 46) { if (s[1] == 46) { if (s[2] == 47) { if (d && n > 0) { *d++ = *s++; n--; } if (d && n > 0) { *d++ = *s++; n--; } if (d && n > 0) { *d++ = *s++; n--; } while (*s == 92 || *s == 47) s++; continue; } } if (0) ; else if (s[1] == 47) { s++; s++; while (*s == 92 || *s == 47) s++; continue; } } if (d && n > 0) { *d++ = *s++; n--; } } if (d) *d = 0; }
// as ._Z1fPKcPci 00ab5204

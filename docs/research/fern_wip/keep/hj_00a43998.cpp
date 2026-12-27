#include "wkc2.h"
char* f(char** p, const char* d) { char* s = *p; if (!s) return 0; if (!d) return s; char* r = s; while (*s) { for (const char* q = d; *q; q++) if (*q == *s) { *s = 0; ++*p; return r; } *p = ++s; } *p = 0; return r; }
// as ._Z1fPPcPKc 00a43998

#include "wkc2.h"
#include "wkc2.h"
struct N { char z[16]; N* nx[4]; };
extern "C" void fn_00212970(void*, int i, N** h, N** t, N* n, N* p, int* c) { if (p) p->nx[i] = n->nx[i]; else h[i] = n->nx[i]; if (t[i] == n) t[i] = p; n->nx[i] = 0; c[i]--;}

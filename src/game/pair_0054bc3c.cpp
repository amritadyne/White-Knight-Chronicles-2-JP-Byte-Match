#include "wkc2.h"
extern char g_0054bc3c_0[];
#define AT(T, o) ((T*)(g_0054bc3c_0 + (o)))
struct T { int a[16]; T& operator=(const T& o) { for (int i = 0; i < 16; i++) a[i] = o.a[i]; return *this; } };
extern "C" void fn_0054bc3c() { T* d = AT(T, 0); T* s = AT(T, -64); for (int i = 0; i < 16; i++) d->a[i] = s->a[i]; }

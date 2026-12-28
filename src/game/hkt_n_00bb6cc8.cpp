// Destructors of the two function statics (std::bad_alloc) in 00bb6d64 and 00bb8f28; there the compiler calls them __tcf_N.
#include "wkc2.h"
extern "C" {
void fn_00badb1c(void*);
extern char g_01379c00[];
extern struct Nm_00bb6cc8 { void *a, *b; } g_01552f48;
void fn_00bb6cc8() throw() { g_01552f48.a = g_01379c00; fn_00badb1c(&g_01552f48.a); }
void fn_00bb6d18() throw() { g_01552f48.b = g_01379c00; fn_00badb1c(&g_01552f48.b); }
}

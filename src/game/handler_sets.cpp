// Sets a handler, or the default one, and returns the old one.
#include "wkc2.h"

extern "C" {



extern void* g_handler_00ab5070;
extern char g_default_00ab5070[];

void* fn_00ab5070(void* handler) {
    void* old = g_handler_00ab5070;
    g_handler_00ab5070 = handler ? handler : g_default_00ab5070;
    return old;
}

extern void* g_handler_00ab509c;
extern char g_default_00ab509c[];

void* fn_00ab509c(void* handler) {
    void* old = g_handler_00ab509c;
    g_handler_00ab509c = handler ? handler : g_default_00ab509c;
    return old;
}

extern void* g_handler_00ab50c8;
extern char g_default_00ab50c8[];

void* fn_00ab50c8(void* handler) {
    void* old = g_handler_00ab50c8;
    g_handler_00ab50c8 = handler ? handler : g_default_00ab50c8;
    return old;
}

}

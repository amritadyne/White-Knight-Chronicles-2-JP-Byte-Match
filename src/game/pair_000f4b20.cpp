#include "wkc2.h"
#include "wkc2.h"
struct T { char u[256]; char b[16]; void (*cb)(); }; struct G { char z[2336]; s8 st; char z1[3]; const char* u; }; extern G g_014a59d8; extern "C" { int fn_00bc50b0(T*); int fn_00bc50c0(T*); int fn_00bc2f10(char*, const char*, int); void fn_000f4a00(); }
extern "C" int fn_000f4b20(char* u, const char* b) { T t; if (fn_00bc50b0(&t)) return 0; fn_00bc2f10(t.u, u, 256); fn_00bc2f10(t.b, b, 16); t.cb = fn_000f4a00; if (fn_00bc50c0(&t)) return 0; g_014a59d8.st = -1; g_014a59d8.u = u; return 1; }

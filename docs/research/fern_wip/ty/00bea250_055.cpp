// flags: -O2
#include "wkc2.h"
extern "C" void fn_00085244(void*);
struct V { u32 x, y, z, w; void set() { y = 0; z = 0; w = 0; x = 0; } void zero() { y = 0; z = 0; w = 0; x = 0; } };
struct M { u32 x, y, z, w; void in() { y = 0; z = 0; w = 0; x = 0; rst(); } void rst() { V* v = (V*)this; v->zero(); } };
struct Bs { virtual ~Bs(); u32 q[9]; M m[6]; Bs() { m[5].in(); m[4].in(); m[3].in(); m[2].in(); m[1].in(); m[0].in(); } };
struct tab_00bea250 : Bs { virtual ~tab_00bea250(); tab_00bea250(); };
tab_00bea250::tab_00bea250() { fn_00085244(this); }

// Script calls that switch one flag of an object: the value from the script
// (on when there is none) or, when a shared handler takes the call, nothing.
#include "wkc2.h"

struct script_args {
    u32 a;
    void* object;
};
struct flag_target {
    void* p;
};
struct flag_state {
    flag_target* target;
};

extern "C" {

extern flag_state g_003383b4_0;
int fn_0003f9e4(void*);
void fn_002e6700(void*, int, bool, int, int);
static bool __attribute__((noinline)) stub_00337188(void* p0, void* p1, int p2) {
    bool r;
    __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2));
    return r;
}

#define SET_FLAG(name, flag)                                                   \
    int name(void* args, int count) {                                          \
        bool on = true;                                                        \
        if (count > 0)                                                         \
            on = fn_0003f9e4(args) != 0;                                       \
        if (on && stub_00337188(((script_args*)((char*)args - 8))->object, args, count)) \
            return 1;                                                          \
        fn_002e6700(g_003383b4_0.target->p, flag, on, 0, 0);                   \
        return 1;                                                              \
    }

SET_FLAG(fn_003383b4, 256)
SET_FLAG(fn_0033849c, 128)
SET_FLAG(fn_00338584, 64)
SET_FLAG(fn_0033866c, 32)
SET_FLAG(fn_00338754, 16)
SET_FLAG(fn_0033883c, 8)
SET_FLAG(fn_00338924, 4)
SET_FLAG(fn_00338a0c, 2)
SET_FLAG(fn_00338af4, 1)

}

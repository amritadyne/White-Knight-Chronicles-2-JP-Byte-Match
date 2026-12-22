// By hand: fn_00c99748 (a call through a global hook, then two objects built
// on the thread memory). The TLS variable is extern (the original keeps its
// address in r31 across calls), the hook a real function pointer, the local
// array initialized in one go (see HANDOFF, TLS address held in a saved register).
#include "wkc2.h"

extern "C" {

void* fn_00c8f588(u32, int, int);
int fn_00c8f930(u32, u32, u32, int);
int fn_00c922e8(void*);
void fn_00ca84bc(void*, void*, int);
void fn_00ca939c(void*, void*);

struct unk_00c99748_l;
struct unk_00c99748_l {
    u32 f_0;
    u32 f_4;
    u32 f_8;
};
extern void* (*g_00c99748_0)(int, void*);
struct tm_c9 { u32 f_0; };
extern __thread tm_c9 tls_00c99748_0;
void* fn_00c99748(int a0, int a1) {
    void* t0;
    void* t1;
    void* t3;
    int t5;
    int t6;
    unk_00c99748_l l = { 0, 0, 0x80000000u };

    t0 = g_00c99748_0(a1, &l);
    t1 = fn_00c8f588(tls_00c99748_0.f_0, (int)(16), (int)(27));
    FIELD(u16, t1, 4) = (u16)(16);
    fn_00ca939c((void*)(t1), (void*)(t0));
    t3 = fn_00c8f588(tls_00c99748_0.f_0, (int)(28), (int)(27));
    FIELD(u16, t3, 4) = (u16)(28);
    fn_00ca84bc((void*)(t3), (void*)(t1), (int)(4096));
    t5 = fn_00c922e8((void*)(t1));
    if ((int)(l.f_8) >= (int)(0)) {
        t6 = fn_00c8f930(tls_00c99748_0.f_0, (u32)(l.f_0), (u32)((u32)(l.f_8) & 0x3fffffff), (int)(24));
    }
    return (void*)(t3);
}

}

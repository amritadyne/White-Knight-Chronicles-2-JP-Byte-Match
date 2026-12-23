extern "C" void stub_any();
#include "wkc2_lock.h"
struct S3_00bdb840 { u32 a, b, c; };
extern "C" { S3_00bdb840 fn_0002b48c(int); void* fn_0002ba04(u32, S3_00bdb840); void fn_00bdb2cc(void*, S3_00bdb840, u32); void* fn_00bc33b0(u32); void fn_00bc33c0(void*); }
enum Hk { OWN, SYSTEM };
struct T_00bdb840 {
    char q[2588]; Hk sys; Lock l;
    void fr(char* p) { if (!sys) { char* r = p - ((u32*)p)[-1]; fn_00bdb2cc(r, fn_0002b48c(10), (u32)(p - ((u32*)p)[-1])); } else fn_00bc33c0(p - ((u32*)p)[-1]); }
};
extern "C" void fn_00bdb840(T_00bdb840* t, char* p) { if (!p) return; Guard<Lock> g(&t->l); t->fr(p); }
// as .fn_00bdb840 00bdb840

#include "wkc2.h"
extern "C" {
void* fn_00bb3234(int);
void fn_00bb247c(void*, void*);
void fn_00bb0f00(void*);
int fn_00b95b68();
int fn_00b97b68();
void fn_00bada68(void*);
extern char g_0102eda0_2[];
}
inline void* operator new(unsigned int, void* p) throw() { return p; }
inline void operator delete(void*, void*) throw() {}
struct nf_str {
    char b[144] __attribute__((aligned(8)));
    nf_str(void* s) { fn_00bb247c(this, s); }
    ~nf_str() { fn_00bb0f00(this); }
};
struct nf_base {
    virtual void nf_k();
    u32 f_4;
    nf_base(u32 a) : f_4(a) {}
    virtual ~nf_base() { fn_00bada68(this); }
};
struct nf_0102eda0 : nf_base {
    int f_8;
    int f_c;
    virtual void nf_k();
    nf_0102eda0(u32 a) : nf_base(a) {
        nf_str s(g_0102eda0_2);
        int x = fn_00b95b68();
        int y = fn_00b97b68();
        f_c = y;
        f_8 = x;
    }
};
extern "C" int fn_0102eda0(nf_base** a0) {
    if (a0) {
        nf_base* v = *a0;
        if (v == 0) {
            void* p = fn_00bb3234(16);
            nf_base* r = 0;
            if (p)
                r = new (p) nf_0102eda0((u32)v);
            *a0 = r;
        }
    }
    return 4;
}

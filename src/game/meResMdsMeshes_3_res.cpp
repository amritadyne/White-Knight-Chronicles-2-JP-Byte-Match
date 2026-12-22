// Hand-written: destructors of a resource class (names are placeholders; a twin of meISceneNode_2_res.cpp).
// The class owns a pointer array (capacity, size, data at 0x10), each
// element freed with fn_00b2decc; two bases with their own vtables, a
// buffer (size, pointer at 0x8) and a root whose destructor is
// fn_00b2e0b0; operator delete is the sized fn_00b2dfdc.
#include "wkc2.h"

extern "C" {
void fn_00b2decc(void*);
void fn_00b2e380(void*, u32);
void fn_00b2e0b0(void*);
void fn_00b2dfdc(void*, int);
}

struct res_00c74ce8_root {
    static void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); }
    ~res_00c74ce8_root() { fn_00b2e0b0(this); }
};
struct res_00c74ce8_buf {
    u32 size;
    void* ptr;
    ~res_00c74ce8_buf() {
        void* p = ptr;
        u32 n = size;
        if (p && n)
            fn_00b2e380(p, n);
        ptr = 0;
        size = 0;
    }
};
struct res_00c74ce8_b1 : res_00c74ce8_root {
    virtual void k1();
    u32 f_4;
    res_00c74ce8_buf m;
    virtual ~res_00c74ce8_b1() {}
};
struct res_00c74ce8_b2 : res_00c74ce8_b1 {
    virtual void k2();
    virtual ~res_00c74ce8_b2() {}
};
struct res_00c74ce8_vec {
    u32 cap;
    u32 size;
    void** data;
    ~res_00c74ce8_vec() {
        if (data) {
            for (u32 i = 0; i < size; i++) {
                void** p = &data[i];
                if (*p) {
                    fn_00b2decc(*p);
                    *p = 0;
                }
            }
            fn_00b2e380(data, cap * 4);
            data = 0;
            cap = 0;
            size = 0;
        }
    }
};
struct res_00c74ce8 : res_00c74ce8_b2 {
    virtual void k3();
    u32 f_10;
    res_00c74ce8_vec v;
    u32 g_0;
    u32 g_1;
    u32 g_2;
    u32 g_3;
    u32 g_4;
    u32 g_5;
    u32 g_6;
    u32 g_7;
    virtual ~res_00c74ce8();
};
res_00c74ce8::~res_00c74ce8() {}

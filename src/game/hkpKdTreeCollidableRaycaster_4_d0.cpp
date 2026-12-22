// By hand: deleting destructor fn_00fddf94 (D2/D1: fn_00fde0b4, a trivial destructor storing the same base vtable): a
// thread-memory free list push, inlined (see HANDOFF, free list deletes).
#include "wkc2.h"
extern "C" {
void fn_01057614(void*, int, unsigned long long, int);
}
struct fl_00fddf94_list {
    void* m_head; int m_num;
    void push(void* p) { m_num++; *(void**)p = m_head; m_head = p; }
};
struct fl_00fddf94_tm {
    char pad_0[36];
    int m_max;
    fl_00fddf94_list m_lists[3];
    void deallocate(void* p) { u32 q = (u32)p; if (m_lists[2].m_num < m_max) m_lists[2].push((void*)q); else fn_01057614(this, 2, q, 2); }
};
struct fl_00fddf94_tls { fl_00fddf94_tm* f_0; };
extern "C" { __thread fl_00fddf94_tls tls_00fddf94_0; }
struct stub_fl_00fddf94_b {
    static void operator delete(void* p) { tls_00fddf94_0.f_0->deallocate(p); }
    virtual ~stub_fl_00fddf94_b() {}
};
struct fl_00fddf94 : stub_fl_00fddf94_b {
    u32 f_4[7];
    virtual ~fl_00fddf94();
};
fl_00fddf94::~fl_00fddf94() {}

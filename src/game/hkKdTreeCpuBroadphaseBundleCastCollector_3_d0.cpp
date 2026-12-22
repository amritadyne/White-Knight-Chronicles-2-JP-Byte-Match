// By hand: deleting destructor fn_00fe3878 (D2/D1: fn_00fe2bc8, a trivial destructor storing the same base vtable): a
// thread-memory free list push, inlined (see HANDOFF, free list deletes).
#include "wkc2.h"
extern "C" {
void fn_01057614(void*, int, unsigned long long, int);
}
struct fl_00fe3878_list {
    void* m_head; int m_num;
    void push(void* p) { m_num++; *(void**)p = m_head; m_head = p; }
};
struct fl_00fe3878_tm {
    char pad_0[36];
    int m_max;
    fl_00fe3878_list m_lists[8];
    void deallocate(void* p) { u32 q = (u32)p; if (m_lists[7].m_num < m_max) m_lists[7].push((void*)q); else fn_01057614(this, 7, q, 2); }
};
struct fl_00fe3878_tls { fl_00fe3878_tm* f_0; };
extern "C" { __thread fl_00fe3878_tls tls_00fe3878_0; }
struct stub_fl_00fe3878_b {
    static void operator delete(void* p) { tls_00fe3878_0.f_0->deallocate(p); }
    virtual ~stub_fl_00fe3878_b() {}
};
struct fl_00fe3878 : stub_fl_00fe3878_b {
    u32 f_4[7];
    virtual ~fl_00fe3878();
};
fl_00fe3878::~fl_00fe3878() {}

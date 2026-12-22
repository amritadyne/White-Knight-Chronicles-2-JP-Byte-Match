// By hand: deleting destructor fn_00fe3dc8 (a twin of hkCpuWorldLinearCastCollector_d0.cpp): a
// thread-memory free list push, inlined (see HANDOFF, free list deletes).
#include "wkc2.h"
extern "C" {
void fn_01057614(void*, int, unsigned long long, int);
}
struct fl_00fe3dc8_list {
    void* m_head; int m_num;
    void push(void* p) { m_num++; *(void**)p = m_head; m_head = p; }
};
struct fl_00fe3dc8_tm {
    char pad_0[36];
    int m_max;
    fl_00fe3dc8_list m_lists[10];
    void deallocate(void* p) { u32 q = (u32)p; if (m_lists[5].m_num < m_max) m_lists[5].push((void*)q); else fn_01057614(this, 5, q, 32); }
};
struct fl_00fe3dc8_tls { fl_00fe3dc8_tm* f_0; };
extern "C" { __thread fl_00fe3dc8_tls tls_00fe3dc8_0; }
struct stub_fl_00fe3dc8_b {
    static void operator delete(void* p) { tls_00fe3dc8_0.f_0->deallocate(p); }
    virtual ~stub_fl_00fe3dc8_b() {}
};
struct fl_00fe3dc8 : stub_fl_00fe3dc8_b {
    u32 f_4[7];
    virtual ~fl_00fe3dc8();
};
fl_00fe3dc8::~fl_00fe3dc8() {}

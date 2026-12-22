// By hand: deleting destructor fn_00fdfc00 (a twin of hkCpuWorldLinearCastCollector_d0.cpp): a
// thread-memory free list push, inlined (see HANDOFF, free list deletes).
#include "wkc2.h"
extern "C" {
void fn_01057614(void*, int, unsigned long long, int);
}
struct fl_00fdfc00_list {
    void* m_head; int m_num;
    void push(void* p) { m_num++; *(void**)p = m_head; m_head = p; }
};
struct fl_00fdfc00_tm {
    char pad_0[36];
    int m_max;
    fl_00fdfc00_list m_lists[10];
    void deallocate(void* p) { u32 q = (u32)p; if (m_lists[5].m_num < m_max) m_lists[5].push((void*)q); else fn_01057614(this, 5, q, 32); }
};
struct fl_00fdfc00_tls { fl_00fdfc00_tm* f_0; };
extern "C" { __thread fl_00fdfc00_tls tls_00fdfc00_0; }
struct stub_fl_00fdfc00_b {
    static void operator delete(void* p) { tls_00fdfc00_0.f_0->deallocate(p); }
    virtual ~stub_fl_00fdfc00_b() {}
};
struct fl_00fdfc00 : stub_fl_00fdfc00_b {
    u32 f_4[7];
    virtual ~fl_00fdfc00();
};
fl_00fdfc00::~fl_00fdfc00() {}

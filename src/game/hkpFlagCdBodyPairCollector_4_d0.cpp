// By hand: deleting destructor fn_00dd4a80 (D2/D1 are the trivial fn_00dd4b10): a
// thread-memory free list push, inlined (see HANDOFF, free list deletes).
#include "wkc2.h"
extern "C" {
void fn_00c8e590(void*, int, unsigned long long, int);
}
struct fl_00dd4a80_list {
    void* m_head; int m_num;
    void push(void* p) { m_num++; *(void**)p = m_head; m_head = p; }
};
struct fl_00dd4a80_tm {
    char pad_0[36];
    int m_max;
    fl_00dd4a80_list m_lists[2];
    void deallocate(void* p) { u32 q = (u32)p; if (m_lists[1].m_num < m_max) m_lists[1].push((void*)q); else fn_00c8e590(this, 1, q, 32); }
};
struct fl_00dd4a80_tls { fl_00dd4a80_tm* f_0; };
extern "C" { __thread fl_00dd4a80_tls tls_00dd4a80_0; }
struct stub_fl_00dd4a80_b {
    static void operator delete(void* p) { tls_00dd4a80_0.f_0->deallocate(p); }
    virtual ~stub_fl_00dd4a80_b() {}
};
struct fl_00dd4a80 : stub_fl_00dd4a80_b {
    u32 f_4[7];
    virtual ~fl_00dd4a80();
};
fl_00dd4a80::~fl_00dd4a80() {}

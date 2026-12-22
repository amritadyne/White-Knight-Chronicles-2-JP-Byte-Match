// By hand: deleting destructor fn_00d8011c (D2/D1 are the trivial fn_00d801ac): a
// thread-memory free list push, inlined (see HANDOFF, free list deletes).
#include "wkc2.h"
extern "C" {
void fn_00c8e590(void*, int, unsigned long long, int);
}
struct fl_00d8011c_list {
    void* m_head; int m_num;
    void push(void* p) { m_num++; *(void**)p = m_head; m_head = p; }
};
struct fl_00d8011c_tm {
    char pad_0[36];
    int m_max;
    fl_00d8011c_list m_lists[4];
    void deallocate(void* p) { u32 q = (u32)p; if (m_lists[3].m_num < m_max) m_lists[3].push((void*)q); else fn_00c8e590(this, 3, q, 32); }
};
struct fl_00d8011c_tls { fl_00d8011c_tm* f_0; };
extern "C" { __thread fl_00d8011c_tls tls_00d8011c_0; }
struct stub_fl_00d8011c_b {
    static void operator delete(void* p) { tls_00d8011c_0.f_0->deallocate(p); }
    virtual ~stub_fl_00d8011c_b() {}
};
struct fl_00d8011c : stub_fl_00d8011c_b {
    u32 f_4[7];
    virtual ~fl_00d8011c();
};
fl_00d8011c::~fl_00d8011c() {}

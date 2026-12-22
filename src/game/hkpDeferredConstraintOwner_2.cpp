#include "wkc2.h"

// Two small hkpDeferredConstraintOwner helpers: store a pointer at 48 and
// step a counter at 32. The counter is reached through a member struct
// (the original addresses it with lwzu after the pointer store).
struct dco_00e31a84 {
    u8 pad[32];
    struct Counter {
        int n;
        void dec() { n--; }
        void inc() { n++; }
    } m_32;
    u8 pad2[12];
    void* m_48;
    void f0(void* x);
    void f1(void* x);
};
void dco_00e31a84::f0(void* x)
{
    m_48 = x;
    m_32.dec();
}
void dco_00e31a84::f1(void* x)
{
    m_48 = x;
    m_32.inc();
}

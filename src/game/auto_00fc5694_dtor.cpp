#include "wkc2.h"

extern "C" void fn_01057194(void* mem, void* p, int numBytes, int cls);
struct tlsr { void* f_0; };
extern __thread tlsr tls_00fc5c70_0;
struct hkReferencedObject {
    void removeReference() const __asm__("fn_01057224");
};
template <typename T> struct hkArray {
    T* m_data;
    int m_size;
    int m_capacityAndFlags;
    enum { CAPACITY_MASK = 0x3fffffff, DONT_DEALLOCATE_FLAG = 0x80000000 };
    int getCapacity() const { return m_capacityAndFlags & CAPACITY_MASK; }
    ~hkArray() {
        if ((m_capacityAndFlags & DONT_DEALLOCATE_FLAG) == 0)
            fn_01057194(tls_00fc5c70_0.f_0, m_data, getCapacity() * sizeof(T), 24);
    }
};
struct e48 { char d[48]; };
struct e64 { char d[64]; } __attribute__((aligned(16)));
struct unk_00fc5c70_a0 {
    hkArray<e48> m_a;
    hkArray<int> m_b;
    char pad_18[16];
    hkArray<e64> m_c;
    hkReferencedObject* m_ref;
    hkArray<short> m_d;
    ~unk_00fc5c70_a0();
};
unk_00fc5c70_a0::~unk_00fc5c70_a0() {
    m_ref->removeReference();
}

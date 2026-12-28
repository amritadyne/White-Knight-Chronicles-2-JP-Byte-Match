extern "C" void stub_any();
extern "C" void stub_any();
#include "wkc2.h"
#define HK_N __null
#include "wkc2_hktimer.h"
template <typename T> struct hkArray_00e3aaa8 {
    T* m_data; int m_size; int m_capacityAndFlags;
    T& operator[](int i) { return m_data[i]; }
    const T& operator[](int i) const { return m_data[i]; }
    int getSize() const { return m_size; }
    void removeAtAndCopy(int index) { m_size--; for (int i = index; i < getSize(); i++) m_data[i] = m_data[i + 1]; }
};
template <typename A> inline int size(A& a) { return a.m_size; }
template <typename T> inline void cleanupNullPointers(hkArray_00e3aaa8<T>& a)
{
    for (int i = a.getSize() - 1; i >= 0; i--) {
        if (a[i] == 0) a.removeAtAndCopy(i);
    }
}
extern __thread hk_mon_stream* hkMonitorStream__m_instance;
struct L_00e3aaa8 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void go(void*);  };
struct Wd_00e3aaa8 { char pad[308]; hkArray_00e3aaa8<L_00e3aaa8*> l; };
extern "C" void fn_00e3aaa8(Wd_00e3aaa8* w, void* a) { hkArray_00e3aaa8<L_00e3aaa8*>& s = w->l; for (int i = s.getSize() - 1; i >= 0; i--) { L_00e3aaa8* l = s[i]; if (l != 0) { HK_TIMER(*hkMonitorStream__m_instance, "TtconBrokenCb", 12); l->go(a); HK_TIMER(*hkMonitorStream__m_instance, "Et", 12); } } cleanupNullPointers(reinterpret_cast<hkArray_00e3aaa8<void*>&>(s)); }
// as .fn_00e3aaa8 00e3aaa8

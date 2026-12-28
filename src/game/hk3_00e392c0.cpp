#include "wkc2.h"
#define HK_N __null
#include "wkc2_hktimer.h"
template <typename T_00e392c0> struct hkArray_00e392c0 {
    T_00e392c0* m_data; int m_size; int m_capacityAndFlags;
    T_00e392c0& operator[](int i) { return m_data[i]; }
    const T_00e392c0& operator[](int i) const { return m_data[i]; }
    int getSize() const { return m_size; } void sync(int& i, int& size) { if (m_size < size) { i -= size - m_size; size = m_size; } }
    void removeAtAndCopy(int index) { m_size--; for (int i = index; i < getSize(); i++) m_data[i] = m_data[i + 1]; }
};
template <typename A> inline int size(A& a) { return a.m_size; }
template <typename T_00e392c0> inline void cleanupNullPointers(hkArray_00e392c0<T_00e392c0>& a)
{
    for (int i = a.getSize() - 1; i >= 0; i--) {
        if (a[i] == 0) a.removeAtAndCopy(i);
    }
}
extern __thread hk_mon_stream* hkMonitorStream__m_instance;
struct hkpListener_00e392c0_00e392c0 { virtual void v0(); virtual void v1(); virtual void callback(void* w); };
struct hkpWorld_00e392c0_00e392c0 { char pad[344]; hkArray_00e392c0<hkpListener_00e392c0_00e392c0*> m_listeners; };
static inline bool lt(int a, int b) { return a < b; } static inline bool gt(int a, int b) { return a > b; } static inline void sync(int& i, int& size, int n) { if (n < size) { i -= size - n; size = n; } } template <class T_00e392c0> static inline void sync(int& i, int& size, hkArray_00e392c0<T_00e392c0>& ls) { if (ls.getSize() < size) { i -= size - ls.getSize(); size = ls.getSize(); } }
extern "C" void fn_00e392c0(hkpWorld_00e392c0_00e392c0* world) { hkArray_00e392c0<hkpListener_00e392c0_00e392c0*>& ls = world->m_listeners; int size = ls.getSize(); for (int i = size - 1; i >= 0; i--) { if (!(ls.getSize() >= size)) { i -= size - ls.getSize(); size = ls.getSize(); } if (ls[i] != 0) { HK_TIMER(*hkMonitorStream__m_instance, "TtpostSimCb", 12); ls[i]->callback(world); HK_TIMER(*hkMonitorStream__m_instance, "Et", 12); } } cleanupNullPointers(reinterpret_cast<hkArray_00e392c0<void*>&>(ls)); }
// as .fn_00e392c0 00e392c0

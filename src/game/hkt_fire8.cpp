#include "wkc2.h"
#define HK_N __null
#include "wkc2_hktimer.h"
template <typename T> struct hkArray {
    T* m_data; u16 m_size; u16 m_capacityAndFlags;
    T& operator[](int i) { return m_data[i]; }
    const T& operator[](int i) const { return m_data[i]; }
    int getSize() const { return m_size; }
    void removeAtAndCopy(int index) { m_size--; for (int i = index; i < m_size; i++) m_data[i] = m_data[i + 1]; }
};
template <typename A> inline int size(A& a) { return a.m_size; }
template <typename T> inline void cleanupNullPointers(hkArray<T>& a)
{
    for (int i = a.getSize() - 1; i >= 0; i--) {
        if (a[i] == 0) a.removeAtAndCopy(i);
    }
}
extern __thread hk_mon_stream* hkMonitorStream__m_instance;
struct hkpListener_00dfc668 {  virtual void callback(void* a); };
struct unk_00dfc668 { void* m_0; void* m_4; void* m_8; void* m_c; void* m_10; };
struct hkpWorld_00dfc668 { char pad[512]; hkArray<hkpListener_00dfc668*> m_listeners; };
extern "C" void fn_00dfc668(hkpWorld_00dfc668* world, unk_00dfc668* a)
{
    a->m_c = world;
    hkArray<hkpListener_00dfc668*>& listeners = world->m_listeners;
    for (int i = listeners.getSize() - 1; i >= 0; i--) {
        if (listeners[i] != 0) {
            HK_TIMER(*hkMonitorStream__m_instance, "TtcpAddCb", 12);
            listeners[i]->callback(a);
            HK_TIMER(*hkMonitorStream__m_instance, "Et", 12);
        }
    }
    cleanupNullPointers(reinterpret_cast<hkArray<void*>&>(listeners));
}

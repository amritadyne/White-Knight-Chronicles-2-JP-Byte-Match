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
struct hkpListener_00dfc858 { virtual void v0(); virtual void v1(); virtual void v2();  virtual void callback(void* a); };
struct unk_00dfc858 { void* m_0; void* m_4; void* m_8; void* m_c; void* m_10; };
struct hkpWorld_00dfc858 { char pad[512]; hkArray<hkpListener_00dfc858*> m_listeners; };
extern "C" void fn_00dfc858(hkpWorld_00dfc858* world, unk_00dfc858* a)
{
    a->m_8 = world;
    hkArray<hkpListener_00dfc858*>& listeners = world->m_listeners;
    for (int i = listeners.getSize() - 1; i >= 0; i--) {
        if (listeners[i] != 0) {
            HK_TIMER(*hkMonitorStream__m_instance, "TtcpProCb", 12);
            listeners[i]->callback(a);
            HK_TIMER(*hkMonitorStream__m_instance, "Et", 12);
        }
    }
    cleanupNullPointers(reinterpret_cast<hkArray<void*>&>(listeners));
}
struct hkpListener_00dfcc38 { virtual void v0();  virtual void callback(void* a); };
struct unk_00dfcc38 { void* m_0; void* m_4; void* m_8; void* m_c; void* m_10; };
struct hkpWorld_00dfcc38 { char pad[512]; hkArray<hkpListener_00dfcc38*> m_listeners; };
extern "C" void fn_00dfcc38(hkpWorld_00dfcc38* world, unk_00dfcc38* a)
{
    a->m_8 = world;
    hkArray<hkpListener_00dfcc38*>& listeners = world->m_listeners;
    for (int i = listeners.getSize() - 1; i >= 0; i--) {
        if (listeners[i] != 0) {
            HK_TIMER(*hkMonitorStream__m_instance, "TtcpConfCb", 12);
            listeners[i]->callback(a);
            HK_TIMER(*hkMonitorStream__m_instance, "Et", 12);
        }
    }
    cleanupNullPointers(reinterpret_cast<hkArray<void*>&>(listeners));
}

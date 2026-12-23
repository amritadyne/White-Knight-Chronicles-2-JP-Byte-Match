#include "wkc2.h"
#define HK_N __null
#include "wkc2_hktimer.h"
template <typename T> struct hkArray {
    T* m_data; int m_size; int m_capacityAndFlags;
    T& operator[](int i) { return m_data[i]; }
    const T& operator[](int i) const { return m_data[i]; }
    int getSize() const { return m_size; }
    void removeAtAndCopy(int index) { m_size--; for (int i = index; i < getSize(); i++) m_data[i] = m_data[i + 1]; }
};
template <typename A> inline int size(A& a) { return a.m_size; }
template <typename T> inline void cleanupNullPointers(hkArray<T>& a)
{
    for (int i = a.getSize() - 1; i >= 0; i--) {
        if (a[i] == 0) a.removeAtAndCopy(i);
    }
}
extern __thread hk_mon_stream* hkMonitorStream__m_instance;
struct hkpListener_00e39d70 { virtual void v0(); virtual void v1(); virtual void v2();  virtual void callback(void* w); };
struct hkpWorld_00e39d70 { char pad[320]; hkArray<hkpListener_00e39d70*> m_listeners; };
extern "C" void fn_00e39d70(hkpWorld_00e39d70* world)
{
    hkArray<hkpListener_00e39d70*>& listeners = world->m_listeners;
    for (int i = listeners.getSize() - 1; i >= 0; i--) {
        if (listeners[i] != 0) {
            HK_TIMER(*hkMonitorStream__m_instance, "TtworldDelCb", 12);
            listeners[i]->callback(world);
            HK_TIMER(*hkMonitorStream__m_instance, "Et", 12);
        }
    }
    cleanupNullPointers(reinterpret_cast<hkArray<void*>&>(listeners));
}
struct hkpListener_00e39f50 { virtual void v0(); virtual void v1();  virtual void callback(void* w); };
struct hkpWorld_00e39f50 { char pad[320]; hkArray<hkpListener_00e39f50*> m_listeners; };
extern "C" void fn_00e39f50(hkpWorld_00e39f50* world)
{
    hkArray<hkpListener_00e39f50*>& listeners = world->m_listeners;
    for (int i = listeners.getSize() - 1; i >= 0; i--) {
        if (listeners[i] != 0) {
            HK_TIMER(*hkMonitorStream__m_instance, "TtworldDelCb", 12);
            listeners[i]->callback(world);
            HK_TIMER(*hkMonitorStream__m_instance, "Et", 12);
        }
    }
    cleanupNullPointers(reinterpret_cast<hkArray<void*>&>(listeners));
}

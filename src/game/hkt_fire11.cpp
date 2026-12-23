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
struct hkpListener_00dfbd88 { virtual void v0(); virtual void v1();  virtual void callback(void* w); };
struct X_00dfbd88 { char pad[8]; hkArray<hkpListener_00dfbd88*> m_listeners; };
struct hkpWorld_00dfbd88 { char pad[220]; X_00dfbd88* m_x; };
extern "C" void fn_00dfbd88(hkpWorld_00dfbd88* world)
{
    if (world->m_x) {
        hkArray<hkpListener_00dfbd88*>& listeners = world->m_x->m_listeners;
        for (int i = listeners.getSize() - 1; i >= 0; i--) {
            if (listeners[i] != 0) {
                HK_TIMER(*hkMonitorStream__m_instance, "TtentAddCb", 12);
                listeners[i]->callback(world);
                HK_TIMER(*hkMonitorStream__m_instance, "Et", 12);
            }
        }
    }
}
struct hkpListener_00dfbed8 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5();  virtual void callback(void* w); };
struct X_00dfbed8 { char pad[8]; hkArray<hkpListener_00dfbed8*> m_listeners; };
struct hkpWorld_00dfbed8 { char pad[220]; X_00dfbed8* m_x; };
extern "C" void fn_00dfbed8(hkpWorld_00dfbed8* world)
{
    if (world->m_x) {
        hkArray<hkpListener_00dfbed8*>& listeners = world->m_x->m_listeners;
        for (int i = listeners.getSize() - 1; i >= 0; i--) {
            if (listeners[i] != 0) {
                HK_TIMER(*hkMonitorStream__m_instance, "TtentDelCb", 12);
                listeners[i]->callback(world);
                HK_TIMER(*hkMonitorStream__m_instance, "Et", 12);
            }
        }
    }
}
struct hkpListener_00dfc028 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4();  virtual void callback(void* w); };
struct X_00dfc028 { char pad[8]; hkArray<hkpListener_00dfc028*> m_listeners; };
struct hkpWorld_00dfc028 { char pad[220]; X_00dfc028* m_x; };
extern "C" void fn_00dfc028(hkpWorld_00dfc028* world)
{
    if (world->m_x) {
        hkArray<hkpListener_00dfc028*>& listeners = world->m_x->m_listeners;
        for (int i = listeners.getSize() - 1; i >= 0; i--) {
            if (listeners[i] != 0) {
                HK_TIMER(*hkMonitorStream__m_instance, "TtsetMotionTypeCb", 12);
                listeners[i]->callback(world);
                HK_TIMER(*hkMonitorStream__m_instance, "Et", 12);
            }
        }
    }
}
struct hkpListener_00dfc178 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3();  virtual void callback(void* w); };
struct X_00dfc178 { char pad[8]; hkArray<hkpListener_00dfc178*> m_listeners; };
struct hkpWorld_00dfc178 { char pad[220]; X_00dfc178* m_x; };
extern "C" void fn_00dfc178(hkpWorld_00dfc178* world)
{
    if (world->m_x) {
        hkArray<hkpListener_00dfc178*>& listeners = world->m_x->m_listeners;
        for (int i = listeners.getSize() - 1; i >= 0; i--) {
            if (listeners[i] != 0) {
                HK_TIMER(*hkMonitorStream__m_instance, "TtsetShapeCb", 12);
                listeners[i]->callback(world);
                HK_TIMER(*hkMonitorStream__m_instance, "Et", 12);
            }
        }
    }
}

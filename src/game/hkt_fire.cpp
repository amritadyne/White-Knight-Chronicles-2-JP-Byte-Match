#include "wkc2.h"
#define HK_N __null
#include "wkc2_hktimer.h"
template <typename T> struct hkArray {
    T* m_data; int m_size; int m_capacityAndFlags;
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
extern const char g_timer_end[];
extern const char g_00e37830[];
struct hkpListener_00e37830 { virtual void v0(); virtual void v1(); virtual void v2();  virtual void callback(void* arg); };
struct hkpWorld_00e37830 { char pad[296]; hkArray<hkpListener_00e37830*> m_listeners; };
extern "C" void fn_00e37830(hkpWorld_00e37830* world, void* arg)
{
    hkArray<hkpListener_00e37830*>& listeners = world->m_listeners;
    for (int i = listeners.getSize() - 1; i >= 0; i--) {
        if (listeners[i] != 0) {
            HK_TIMER(*hkMonitorStream__m_instance, g_00e37830, 12);
            listeners[i]->callback(arg);
            HK_TIMER(*hkMonitorStream__m_instance, g_timer_end, 12);
        }
    }
    cleanupNullPointers(reinterpret_cast<hkArray<void*>&>(listeners));
}
extern const char g_00e381d0[];
struct hkpListener_00e381d0 { virtual void v0(); virtual void v1(); virtual void v2();  virtual void callback(void* arg); };
struct hkpWorld_00e381d0 { char pad[344]; hkArray<hkpListener_00e381d0*> m_listeners; };
extern "C" void fn_00e381d0(hkpWorld_00e381d0* world, void* arg)
{
    hkArray<hkpListener_00e381d0*>& listeners = world->m_listeners;
    for (int i = listeners.getSize() - 1; i >= 0; i--) {
        if (listeners[i] != 0) {
            HK_TIMER(*hkMonitorStream__m_instance, g_00e381d0, 12);
            listeners[i]->callback(arg);
            HK_TIMER(*hkMonitorStream__m_instance, g_timer_end, 12);
        }
    }
    cleanupNullPointers(reinterpret_cast<hkArray<void*>&>(listeners));
}
extern const char g_00e383b0[];
struct hkpListener_00e383b0 { virtual void v0(); virtual void v1();  virtual void callback(void* arg); };
struct hkpWorld_00e383b0 { char pad[272]; hkArray<hkpListener_00e383b0*> m_listeners; };
extern "C" void fn_00e383b0(hkpWorld_00e383b0* world, void* arg)
{
    hkArray<hkpListener_00e383b0*>& listeners = world->m_listeners;
    for (int i = listeners.getSize() - 1; i >= 0; i--) {
        if (listeners[i] != 0) {
            HK_TIMER(*hkMonitorStream__m_instance, g_00e383b0, 12);
            listeners[i]->callback(arg);
            HK_TIMER(*hkMonitorStream__m_instance, g_timer_end, 12);
        }
    }
    cleanupNullPointers(reinterpret_cast<hkArray<void*>&>(listeners));
}
extern const char g_00e38590[];
struct hkpListener_00e38590 { virtual void v0(); virtual void v1();  virtual void callback(void* arg); };
struct hkpWorld_00e38590 { char pad[284]; hkArray<hkpListener_00e38590*> m_listeners; };
extern "C" void fn_00e38590(hkpWorld_00e38590* world, void* arg)
{
    hkArray<hkpListener_00e38590*>& listeners = world->m_listeners;
    for (int i = listeners.getSize() - 1; i >= 0; i--) {
        if (listeners[i] != 0) {
            HK_TIMER(*hkMonitorStream__m_instance, g_00e38590, 12);
            listeners[i]->callback(arg);
            HK_TIMER(*hkMonitorStream__m_instance, g_timer_end, 12);
        }
    }
    cleanupNullPointers(reinterpret_cast<hkArray<void*>&>(listeners));
}
extern const char g_00e38770[];
struct hkpListener_00e38770 { virtual void v0(); virtual void v1(); virtual void v2();  virtual void callback(void* arg); };
struct hkpWorld_00e38770 { char pad[272]; hkArray<hkpListener_00e38770*> m_listeners; };
extern "C" void fn_00e38770(hkpWorld_00e38770* world, void* arg)
{
    hkArray<hkpListener_00e38770*>& listeners = world->m_listeners;
    for (int i = listeners.getSize() - 1; i >= 0; i--) {
        if (listeners[i] != 0) {
            HK_TIMER(*hkMonitorStream__m_instance, g_00e38770, 12);
            listeners[i]->callback(arg);
            HK_TIMER(*hkMonitorStream__m_instance, g_timer_end, 12);
        }
    }
    cleanupNullPointers(reinterpret_cast<hkArray<void*>&>(listeners));
}
extern const char g_00e38950[];
struct hkpListener_00e38950 { virtual void v0(); virtual void v1();  virtual void callback(void* arg); };
struct hkpWorld_00e38950 { char pad[296]; hkArray<hkpListener_00e38950*> m_listeners; };
extern "C" void fn_00e38950(hkpWorld_00e38950* world, void* arg)
{
    hkArray<hkpListener_00e38950*>& listeners = world->m_listeners;
    for (int i = listeners.getSize() - 1; i >= 0; i--) {
        if (listeners[i] != 0) {
            HK_TIMER(*hkMonitorStream__m_instance, g_00e38950, 12);
            listeners[i]->callback(arg);
            HK_TIMER(*hkMonitorStream__m_instance, g_timer_end, 12);
        }
    }
    cleanupNullPointers(reinterpret_cast<hkArray<void*>&>(listeners));
}
extern const char g_00e38b30[];
struct hkpListener_00e38b30 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4();  virtual void callback(void* arg); };
struct hkpWorld_00e38b30 { char pad[284]; hkArray<hkpListener_00e38b30*> m_listeners; };
extern "C" void fn_00e38b30(hkpWorld_00e38b30* world, void* arg)
{
    hkArray<hkpListener_00e38b30*>& listeners = world->m_listeners;
    for (int i = listeners.getSize() - 1; i >= 0; i--) {
        if (listeners[i] != 0) {
            HK_TIMER(*hkMonitorStream__m_instance, g_00e38b30, 12);
            listeners[i]->callback(arg);
            HK_TIMER(*hkMonitorStream__m_instance, g_timer_end, 12);
        }
    }
    cleanupNullPointers(reinterpret_cast<hkArray<void*>&>(listeners));
}
extern const char g_00e38d10[];
struct hkpListener_00e38d10 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3();  virtual void callback(void* arg); };
struct hkpWorld_00e38d10 { char pad[284]; hkArray<hkpListener_00e38d10*> m_listeners; };
extern "C" void fn_00e38d10(hkpWorld_00e38d10* world, void* arg)
{
    hkArray<hkpListener_00e38d10*>& listeners = world->m_listeners;
    for (int i = listeners.getSize() - 1; i >= 0; i--) {
        if (listeners[i] != 0) {
            HK_TIMER(*hkMonitorStream__m_instance, g_00e38d10, 12);
            listeners[i]->callback(arg);
            HK_TIMER(*hkMonitorStream__m_instance, g_timer_end, 12);
        }
    }
    cleanupNullPointers(reinterpret_cast<hkArray<void*>&>(listeners));
}
extern const char g_00e38ef0[];
struct hkpListener_00e38ef0 { virtual void v0(); virtual void v1(); virtual void v2();  virtual void callback(void* arg); };
struct hkpWorld_00e38ef0 { char pad[284]; hkArray<hkpListener_00e38ef0*> m_listeners; };
extern "C" void fn_00e38ef0(hkpWorld_00e38ef0* world, void* arg)
{
    hkArray<hkpListener_00e38ef0*>& listeners = world->m_listeners;
    for (int i = listeners.getSize() - 1; i >= 0; i--) {
        if (listeners[i] != 0) {
            HK_TIMER(*hkMonitorStream__m_instance, g_00e38ef0, 12);
            listeners[i]->callback(arg);
            HK_TIMER(*hkMonitorStream__m_instance, g_timer_end, 12);
        }
    }
    cleanupNullPointers(reinterpret_cast<hkArray<void*>&>(listeners));
}
extern const char g_00e3ac80[];
struct hkpListener_00e3ac80 { virtual void v0(); virtual void v1(); virtual void v2();  virtual void callback(void* arg); };
struct hkpWorld_00e3ac80 { char pad[308]; hkArray<hkpListener_00e3ac80*> m_listeners; };
extern "C" void fn_00e3ac80(hkpWorld_00e3ac80* world, void* arg)
{
    hkArray<hkpListener_00e3ac80*>& listeners = world->m_listeners;
    for (int i = listeners.getSize() - 1; i >= 0; i--) {
        if (listeners[i] != 0) {
            HK_TIMER(*hkMonitorStream__m_instance, g_00e3ac80, 12);
            listeners[i]->callback(arg);
            HK_TIMER(*hkMonitorStream__m_instance, g_timer_end, 12);
        }
    }
    cleanupNullPointers(reinterpret_cast<hkArray<void*>&>(listeners));
}
extern const char g_00e3ae60[];
struct hkpListener_00e3ae60 { virtual void v0(); virtual void v1();  virtual void callback(void* arg); };
struct hkpWorld_00e3ae60 { char pad[308]; hkArray<hkpListener_00e3ae60*> m_listeners; };
extern "C" void fn_00e3ae60(hkpWorld_00e3ae60* world, void* arg)
{
    hkArray<hkpListener_00e3ae60*>& listeners = world->m_listeners;
    for (int i = listeners.getSize() - 1; i >= 0; i--) {
        if (listeners[i] != 0) {
            HK_TIMER(*hkMonitorStream__m_instance, g_00e3ae60, 12);
            listeners[i]->callback(arg);
            HK_TIMER(*hkMonitorStream__m_instance, g_timer_end, 12);
        }
    }
    cleanupNullPointers(reinterpret_cast<hkArray<void*>&>(listeners));
}
extern const char g_00e3b040[];
struct hkpListener_00e3b040 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3();  virtual void callback(void* arg); };
struct hkpWorld_00e3b040 { char pad[296]; hkArray<hkpListener_00e3b040*> m_listeners; };
extern "C" void fn_00e3b040(hkpWorld_00e3b040* world, void* arg)
{
    hkArray<hkpListener_00e3b040*>& listeners = world->m_listeners;
    for (int i = listeners.getSize() - 1; i >= 0; i--) {
        if (listeners[i] != 0) {
            HK_TIMER(*hkMonitorStream__m_instance, g_00e3b040, 12);
            listeners[i]->callback(arg);
            HK_TIMER(*hkMonitorStream__m_instance, g_timer_end, 12);
        }
    }
    cleanupNullPointers(reinterpret_cast<hkArray<void*>&>(listeners));
}

#include "wkc2.h"
#define HK_N __null
#include "wkc2_hktimer.h"
template <typename T> struct sA { T* m_data; u16 m_size; u16 m_capacityAndFlags; T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; } int getSize() const { return m_size; }
  void removeAtAndCopy(int index) { m_size--; for (int i = index; i < m_size; i++) m_data[i] = m_data[i + 1]; } };
template <typename T> inline void cleanupNullPointers(sA<T>& a) { for (int i = a.getSize() - 1; i >= 0; i--) { if (a[i] == 0) a.removeAtAndCopy(i); } }
template <typename T> struct hA { T* m_data; int m_size; int m_capacityAndFlags; T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; } int getSize() const { return m_size; }
  void removeAtAndCopy(int index) { --m_size; for (int i = index; i < this->getSize(); i++) m_data[i] = m_data[i + 1]; } };
template <typename T> inline void cleanupNullPointers(hA<T>& a) { for (int i = a.getSize() - 1; i >= 0; i--) { if (a[i] == 0) a.removeAtAndCopy(i); } }
extern __thread hk_mon_stream* hkMonitorStream__m_instance;
struct En; struct Ph; struct L1 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void cb(void* e); }; struct L2 { virtual void v0(); virtual void v1(); virtual void cb(En* e); };
struct Ext { sA<L2*> m_0; }; struct En { u32 p[55]; Ext* m_dc; }; struct Is { u32 p[18]; hA<En*> m_48; };
struct Wo { u32 p[34]; int m_88; int m_8c; int m_90; int m_94; char m_98; int m_9c; int m_a0; u32 q[42]; hA<L1*> m_14c; void f0() __asm__("fn_00e05df0"); void f1() __asm__("fn_00e05e24");
  void lock() { m_90++; } void unlock() { if (--m_90 == 0 && !m_98) { if (m_88) f1(); if (m_a0 == 1 && m_8c) f0(); } } };
extern "C" void fn_00e394b0(Wo* w, Is* a) { w->lock();
  { hA<L1*>& l = w->m_14c; for (int i = l.getSize() - 1; i >= 0; i--) { if (l[i] != 0) { HK_TIMER(*hkMonitorStream__m_instance, "TtislDeacCb", 12); l[i]->cb(a); HK_TIMER(*hkMonitorStream__m_instance, "Et", 12); } } cleanupNullPointers(reinterpret_cast<hA<void*>&>(l)); }
  for (int k = 0; k < a->m_48.getSize(); k++) { Ext* x = a->m_48.m_data[k]->m_dc; if (x) { sA<L2*>& l = x->m_0; for (int i = l.getSize() - 1; i >= 0; i--) { if (l[i] != 0) { HK_TIMER(*hkMonitorStream__m_instance, "TtentDeacCb", 12); l[i]->cb(a->m_48.m_data[k]); HK_TIMER(*hkMonitorStream__m_instance, "Et", 12); } } cleanupNullPointers(reinterpret_cast<sA<void*>&>(l)); } }
  w->unlock(); }
// as .fn_00e394b0 00e394b0

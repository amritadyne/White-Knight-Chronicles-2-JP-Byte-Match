// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dff558 { char m_bool; hkBool_00dff558() {} hkBool_00dff558(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dff558 { int m_finishing; };
struct hkThreadMemory_00dff558 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dff558* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dff558 { hkBaseObject_00dff558() {} virtual ~hkBaseObject_00dff558() ; virtual void __first_virtual(); };
struct hkReferencedObject_00dff558 : hkBaseObject_00dff558 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00dff558() { m_referenceCount = 1; } hkReferencedObject_00dff558(const hkReferencedObject_00dff558&) { m_referenceCount = 1; }
    hkReferencedObject_00dff558(hkFinishLoadedObjectFlag_00dff558) {}
    virtual ~hkReferencedObject_00dff558() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dff558* b = static_cast<hkReferencedObject_00dff558*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dff558* b = static_cast<hkReferencedObject_00dff558*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dff558> struct hkArray_00dff558 { T_00dff558* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dff558() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dff558(hkFinishLoadedObjectFlag_00dff558) {}
  ~hkArray_00dff558() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dff558), 24); }
  T_00dff558& operator[](int i) { return m_data[i]; } const T_00dff558& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dff558* begin() { return m_data; }
  void pushBack(const T_00dff558& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dff558)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Cd_00dff558; struct AP_00dff558; struct Ev_00dff558 { AP_00dff558* a; Cd_00dff558* b; hkBool_00dff558 c; }; struct Ls_00dff558 { virtual void a0(const Ev_00dff558& e); virtual void a1(const Ev_00dff558& e); }; struct AP_00dff558 { u32 z[34]; hkArray_00dff558<Ls_00dff558*> m_136; u32 y[11]; hkArray_00dff558<Cd_00dff558*> m_192; hkBool_00dff558 m_204; void rm(Cd_00dff558* c); }; static inline int ia(const hkArray_00dff558<Cd_00dff558*>& a, Cd_00dff558* k) { for (int i = 0; i < a.getSize(); i++) if (a[i] == k) return i; return -1; }
void AP_00dff558::rm(Cd_00dff558* c) { const int i = ia(m_192, c); bool f = i >= 0; Ev_00dff558 e; e.b = c; e.c = f; e.a = this; { for (int j = m_136.getSize() - 1; j >= 0; j--) if (m_136[j]) m_136[j]->a1(e); } if (f) { m_192.removeAt(i); m_204 = true; } }
// as ._ZN11AP_00dff5582rmEP11Cd_00dff558 00dff558

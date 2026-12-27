// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cba920 { char m_bool; hkBool_00cba920() {} hkBool_00cba920(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cba920 { int m_finishing; };
struct hkThreadMemory_00cba920 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cba920* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cba920 { virtual ~hkBaseObject_00cba920() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cba920 : hkBaseObject_00cba920 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cba920() { m_referenceCount = 1; }
    hkReferencedObject_00cba920(hkFinishLoadedObjectFlag_00cba920) {}
    virtual ~hkReferencedObject_00cba920() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cba920* b = static_cast<hkReferencedObject_00cba920*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cba920* b = static_cast<hkReferencedObject_00cba920*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cba920> struct hkArray_00cba920 { T_00cba920* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cba920() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cba920(hkFinishLoadedObjectFlag_00cba920) {}
  ~hkArray_00cba920() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cba920), 24); }
  T_00cba920& operator[](int i) { return m_data[i]; } const T_00cba920& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cba920* begin() { return m_data; }
  void pushBack(const T_00cba920& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cba920)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct K_00cba920 { hkBool_00cba920 q() const __asm__("fn_00c931ac"); }; struct D_00cba920 { virtual void a(); virtual void b(); virtual void c(); virtual void d(); virtual void e(void* a, void* b, int x, int y); virtual void f(K_00cba920* k, void* a, void* b); };
void f_00cba920(void* a, void* b, K_00cba920* k, D_00cba920* d) { if (b) { if (k->q()) d->e(a, b, 0, 0); else d->f(k, a, b); } }
// as ._Z10f_00cba920PvS_P10K_00cba920P10D_00cba920 00cba920

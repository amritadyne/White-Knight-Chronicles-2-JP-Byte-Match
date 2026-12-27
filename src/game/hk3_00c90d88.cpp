// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c90d88 { char m_bool; hkBool_00c90d88() {} hkBool_00c90d88(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c90d88 { int m_finishing; };
struct hkThreadMemory_00c90d88 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c90d88* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c90d88 { hkBaseObject_00c90d88() { }  hkBaseObject_00c90d88(int) {} virtual ~hkBaseObject_00c90d88() ; virtual void __first_virtual(); };
struct hkReferencedObject_00c90d88 : hkBaseObject_00c90d88 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00c90d88() { m_referenceCount = 1; } hkReferencedObject_00c90d88(const hkReferencedObject_00c90d88&) { m_referenceCount = 1; }
    hkReferencedObject_00c90d88(hkFinishLoadedObjectFlag_00c90d88) {}
    virtual ~hkReferencedObject_00c90d88() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c90d88* b = static_cast<hkReferencedObject_00c90d88*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c90d88* b = static_cast<hkReferencedObject_00c90d88*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c90d88> struct hkArray_00c90d88 { T_00c90d88* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c90d88() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c90d88(hkFinishLoadedObjectFlag_00c90d88) {}
  ~hkArray_00c90d88() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c90d88), 24); }
  T_00c90d88& operator[](int i) { return m_data[i]; } const T_00c90d88& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c90d88* begin() { return m_data; }
  void pushBack(const T_00c90d88& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c90d88)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Rf_00c90d88 { virtual ~Rf_00c90d88(); u32 z[3]; int m_16; }; extern Rf_00c90d88* g_01557290;
void f_00c90d88(Rf_00c90d88* p) { if (p) p->m_16++; Rf_00c90d88* o = g_01557290; if (o && --o->m_16 == 0) delete o; g_01557290 = p; }
// as ._Z10f_00c90d88P11Rf_00c90d88 00c90d88

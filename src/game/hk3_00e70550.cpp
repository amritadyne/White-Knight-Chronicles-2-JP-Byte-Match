// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e70550 { char m_bool; hkBool_00e70550() {} hkBool_00e70550(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e70550 { int m_finishing; };
struct hkThreadMemory_00e70550 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e70550* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e70550 {  virtual ~hkBaseObject_00e70550() ; virtual void __first_virtual(); };
struct hkReferencedObject_00e70550 : hkBaseObject_00e70550 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00e70550() : m_referenceCount(1) {} hkReferencedObject_00e70550(const hkReferencedObject_00e70550&) { m_referenceCount = 1; }
    hkReferencedObject_00e70550(hkFinishLoadedObjectFlag_00e70550) {}
    virtual ~hkReferencedObject_00e70550() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e70550* b = static_cast<hkReferencedObject_00e70550*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e70550* b = static_cast<hkReferencedObject_00e70550*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e70550> struct hkArray_00e70550 { T_00e70550* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e70550() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e70550(hkFinishLoadedObjectFlag_00e70550) {}
  ~hkArray_00e70550() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e70550), 24); }
  T_00e70550& operator[](int i) { return m_data[i]; } const T_00e70550& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e70550* begin() { return m_data; }
  void pushBack(const T_00e70550& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e70550)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ac_00e70550 { u32 z[3]; void* m_12; }; struct SI_00e70550 { u32 z[9]; u32 a : 8; u32 b : 2; u32 b2 : 2; u32 c : 2; u32 d : 18; u32 y[4]; hkArray_00e70550<Ac_00e70550*> m_56; void r(Ac_00e70550* e); }; 
void SI_00e70550::r(Ac_00e70550* e) { hkArray_00e70550<Ac_00e70550*>& a = m_56; int j = -1; for (int i = 0; i < a.m_size; i++) { if ((Ac_00e70550*)a[i] == (Ac_00e70550*)e) { j = i; break; } } a[j] = 0; e->m_12 = 0; b = 1; c = 1; }
// as ._ZN11SI_00e705501rEP11Ac_00e70550 00e70550

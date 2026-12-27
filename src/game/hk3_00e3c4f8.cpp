// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e3c4f8 { char m_bool; hkBool_00e3c4f8() {} hkBool_00e3c4f8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e3c4f8 { int m_finishing; };
struct hkThreadMemory_00e3c4f8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e3c4f8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e3c4f8 {  virtual ~hkBaseObject_00e3c4f8() ; virtual void __first_virtual(); };
struct hkReferencedObject_00e3c4f8 : hkBaseObject_00e3c4f8 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00e3c4f8() : m_referenceCount(1) {} hkReferencedObject_00e3c4f8(const hkReferencedObject_00e3c4f8&) { m_referenceCount = 1; }
    hkReferencedObject_00e3c4f8(hkFinishLoadedObjectFlag_00e3c4f8) {}
    virtual ~hkReferencedObject_00e3c4f8() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e3c4f8* b = static_cast<hkReferencedObject_00e3c4f8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e3c4f8* b = static_cast<hkReferencedObject_00e3c4f8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e3c4f8> struct hkArray_00e3c4f8 { T_00e3c4f8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e3c4f8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e3c4f8(hkFinishLoadedObjectFlag_00e3c4f8) {}
  ~hkArray_00e3c4f8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e3c4f8), 24); }
  T_00e3c4f8& operator[](int i) { return m_data[i]; } const T_00e3c4f8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e3c4f8* begin() { return m_data; }
  void pushBack(const T_00e3c4f8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e3c4f8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" { void fn_00c924ac(); void fn_00c918a4(); } struct E4_00e3c4f8 { hkReferencedObject_00e3c4f8* a; hkReferencedObject_00e3c4f8* b; void* c; void* d; }; struct Ar_00e3c4f8 { E4_00e3c4f8* d; int n; int c; void rs(int k) __asm__("fn_00c86620"); E4_00e3c4f8& ex() { if (n == (c & 0x3fffffff)) rs(16); return d[n++]; } }; struct Wd_00e3c4f8 { u32 z[35]; int m_140; }; struct WE_00e3c4f8 { u32 z[3]; Wd_00e3c4f8* m_12; u32 y[3]; Ar_00e3c4f8 m_28; void a(hkReferencedObject_00e3c4f8* a, hkReferencedObject_00e3c4f8* b, void* c, void* d); };
void WE_00e3c4f8::a(hkReferencedObject_00e3c4f8* a, hkReferencedObject_00e3c4f8* b, void* c, void* d) { fn_00c924ac(); m_12->m_140++; E4_00e3c4f8& e = m_28.ex(); e.a = a; e.b = b; e.c = c; e.d = d; a->addReference(); b->addReference(); fn_00c918a4(); }
// as ._ZN11WE_00e3c4f81aEP27hkReferencedObject_00e3c4f8S1_PvS2_ 00e3c4f8

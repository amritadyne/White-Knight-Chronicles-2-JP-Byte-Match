// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ca99d8 { char m_bool; hkBool_00ca99d8() {} hkBool_00ca99d8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ca99d8 { int m_finishing; };
struct hkThreadMemory_00ca99d8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ca99d8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ca99d8 {  virtual ~hkBaseObject_00ca99d8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ca99d8 : hkBaseObject_00ca99d8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00ca99d8() { m_referenceCount = 1; } 
    hkReferencedObject_00ca99d8(hkFinishLoadedObjectFlag_00ca99d8) {}
    virtual ~hkReferencedObject_00ca99d8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ca99d8* b = static_cast<hkReferencedObject_00ca99d8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ca99d8* b = static_cast<hkReferencedObject_00ca99d8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ca99d8> struct hkArray_00ca99d8 { T_00ca99d8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ca99d8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ca99d8(hkFinishLoadedObjectFlag_00ca99d8) {}
  ~hkArray_00ca99d8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ca99d8), 24); }
  T_00ca99d8& operator[](int i) { return m_data[i]; } const T_00ca99d8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ca99d8* begin() { return m_data; }
  void pushBack(const T_00ca99d8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ca99d8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" void fn_00cd83c8(void* a, void* b); struct Bl_00ca99d8 { u32 a, b; }; struct Th_00ca99d8 { u32 m_0, z[3], m_16; }; struct Jp_00ca99d8 : hkReferencedObject_00ca99d8 { u32 z[2]; int m_16; u32 y[3]; char* m_32; Th_00ca99d8* m_36[6]; void gm(hkArray_00ca99d8<Bl_00ca99d8>& o); }; void Jp_00ca99d8::gm(hkArray_00ca99d8<Bl_00ca99d8>& o) { for (int i = 0; i < m_16; i++) { fn_00cd83c8(m_36[i], m_32 + 664); if (o.m_size == (o.m_capacityAndFlags & 0x3fffffff)) fn_00c86620(&o, 8); Bl_00ca99d8& b = o.m_data[o.m_size++]; b.a = m_36[i]->m_16; b.b = m_36[i]->m_0; } }
// as ._ZN11Jp_00ca99d82gmER16hkArray_00ca99d8I11Bl_00ca99d8E 00ca99d8

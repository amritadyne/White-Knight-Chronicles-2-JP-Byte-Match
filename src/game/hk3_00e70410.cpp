// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e70410 { char m_bool; hkBool_00e70410() {} hkBool_00e70410(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e70410 { int m_finishing; };
struct hkThreadMemory_00e70410 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e70410* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e70410 { hkBaseObject_00e70410() {} virtual ~hkBaseObject_00e70410() ; virtual void __first_virtual(); };
struct hkReferencedObject_00e70410 : hkBaseObject_00e70410 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00e70410() { m_referenceCount = 1; } 
    hkReferencedObject_00e70410(hkFinishLoadedObjectFlag_00e70410) {}
    virtual ~hkReferencedObject_00e70410() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e70410* b = static_cast<hkReferencedObject_00e70410*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e70410* b = static_cast<hkReferencedObject_00e70410*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e70410> struct hkArray_00e70410 { T_00e70410* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e70410() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e70410(hkFinishLoadedObjectFlag_00e70410) {}
  ~hkArray_00e70410() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e70410), 24); }
  T_00e70410& operator[](int i) { return m_data[i]; } const T_00e70410& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e70410* begin() { return m_data; }
  void pushBack(const T_00e70410& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e70410)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct SI_00e70410; struct En_00e70410 { u8 z[164]; u16 m_164; u16 y; u32 x[8]; SI_00e70410* m_200; }; struct SI_00e70410 { u32 z[9]; u32 a : 8; u32 b : 2; u32 c : 22; u32 y[8]; hkArray_00e70410<En_00e70410*> m_72; void r(En_00e70410* e); }; static inline void pb(hkArray_00e70410<En_00e70410*>& a) { a.m_size--; } static inline En_00e70410*& bk(hkArray_00e70410<En_00e70410*>& a) { return a[a.m_size - 1]; }
void SI_00e70410::r(En_00e70410* e) { hkArray_00e70410<En_00e70410*>& a = m_72; a[e->m_164] = a[a.m_size - 1]; a[e->m_164]->m_164 = e->m_164; pb(a); e->m_200 = 0; e->m_164 = 0xffff; b = 1; }
// as ._ZN11SI_00e704101rEP11En_00e70410 00e70410

// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f53e74 { char m_bool; hkBool_00f53e74() {} hkBool_00f53e74(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f53e74 { int m_finishing; };
struct hkThreadMemory_00f53e74 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f53e74* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f53e74 {  virtual ~hkBaseObject_00f53e74() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f53e74 : hkBaseObject_00f53e74 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f53e74() { m_referenceCount = 1; } 
    hkReferencedObject_00f53e74(hkFinishLoadedObjectFlag_00f53e74) {}
    virtual ~hkReferencedObject_00f53e74() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f53e74* b = static_cast<hkReferencedObject_00f53e74*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f53e74* b = static_cast<hkReferencedObject_00f53e74*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f53e74> struct hkArray_00f53e74 { T_00f53e74* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f53e74() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f53e74(hkFinishLoadedObjectFlag_00f53e74) {}
  ~hkArray_00f53e74() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f53e74), 24); }
  T_00f53e74& operator[](int i) { return m_data[i]; } const T_00f53e74& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f53e74* begin() { return m_data; }
  void pushBack(const T_00f53e74& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f53e74)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" void* fn_01057264(void* t, int n, int c); struct RO_00f53e74 : hkBaseObject_00f53e74 { u16 m_4, m_6; RO_00f53e74() { m_6 = 1; } RO_00f53e74(const RO_00f53e74& o) { m_6 = 1; } void* operator new(__SIZE_TYPE__ n) { RO_00f53e74* p = (RO_00f53e74*)fn_01057264(TM, n, 11); p->m_4 = n; return p; } }; struct DS_00f53e74 : RO_00f53e74 { DS_00f53e74() {} DS_00f53e74(const DS_00f53e74& o) { *this = o; } virtual DS_00f53e74* c() const; }; struct AS_00f53e74 : DS_00f53e74 { float m_8, m_12; u8 m_16, m_17; AS_00f53e74() {}  virtual AS_00f53e74* c() const; };
AS_00f53e74* AS_00f53e74::c() const { return new AS_00f53e74(*this); }
// as ._ZNK11AS_00f53e741cEv 00f53e74

// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c91664 { char m_bool; hkBool_00c91664() {} hkBool_00c91664(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c91664 { int m_finishing; };
struct hkThreadMemory_00c91664 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c91664* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c91664 {  virtual ~hkBaseObject_00c91664() {} virtual void __first_virtual(); };
struct hkReferencedObject_00c91664 : hkBaseObject_00c91664 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00c91664() { m_referenceCount = 1; } 
    hkReferencedObject_00c91664(hkFinishLoadedObjectFlag_00c91664) {}
    virtual ~hkReferencedObject_00c91664() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c91664* b = static_cast<hkReferencedObject_00c91664*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c91664* b = static_cast<hkReferencedObject_00c91664*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c91664> struct hkArray_00c91664 { T_00c91664* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c91664() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c91664(hkFinishLoadedObjectFlag_00c91664) {}
  ~hkArray_00c91664() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c91664), 24); }
  T_00c91664& operator[](int i) { return m_data[i]; } const T_00c91664& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c91664* begin() { return m_data; }
  void pushBack(const T_00c91664& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c91664)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct B22_00c91664 : hkBaseObject_00c91664 { u16 m_mem, m_ref; B22_00c91664() { m_ref = 1; } virtual ~B22_00c91664() {} void* operator new(__SIZE_TYPE__ n) { B22_00c91664* b = static_cast<B22_00c91664*>(TM->allocateChunk(n, 22)); b->m_mem = (u16)n; return b; } void operator delete(void* p) { TM->deallocateChunk(p, static_cast<B22_00c91664*>(p)->m_mem, 22); } };
struct XB_00c91664 : hkBaseObject_00c91664 { u16 m_mem, m_ref; virtual ~XB_00c91664(); void operator delete(void* p) { TM->deallocateChunk(p, static_cast<XB_00c91664*>(p)->m_mem, 22); } };
XB_00c91664::~XB_00c91664() {}
// as ._ZN11XB_00c91664D0Ev 00c91664

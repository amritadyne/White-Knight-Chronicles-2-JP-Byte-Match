// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f5abfc { char m_bool; hkBool_00f5abfc() {} hkBool_00f5abfc(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f5abfc { int m_finishing; };
struct hkThreadMemory_00f5abfc { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f5abfc* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f5abfc {  virtual ~hkBaseObject_00f5abfc() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f5abfc : hkBaseObject_00f5abfc {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00f5abfc() { m_referenceCount = 1; } hkReferencedObject_00f5abfc(const hkReferencedObject_00f5abfc&) { m_referenceCount = 1; }
    hkReferencedObject_00f5abfc(hkFinishLoadedObjectFlag_00f5abfc) {}
    virtual ~hkReferencedObject_00f5abfc() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f5abfc* b = static_cast<hkReferencedObject_00f5abfc*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f5abfc* b = static_cast<hkReferencedObject_00f5abfc*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f5abfc> struct hkArray_00f5abfc { T_00f5abfc* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f5abfc() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f5abfc(hkFinishLoadedObjectFlag_00f5abfc) {}
  ~hkArray_00f5abfc() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f5abfc), 24); }
  T_00f5abfc& operator[](int i) { return m_data[i]; } const T_00f5abfc& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f5abfc* begin() { return m_data; }
  void pushBack(const T_00f5abfc& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f5abfc)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ar_00f5abfc { void** d; int n; int c; void rs(int k) __asm__("fn_010572f4"); void pb(void* v) { if (n == (c & 0x3fffffff)) rs(4); d[n++] = v; } }; struct CL_00f5abfc { u32 z[4]; void* m_16; void g(Ar_00f5abfc& a) const; };
void CL_00f5abfc::g(Ar_00f5abfc& a) const { a.pb(m_16); }
// as ._ZNK11CL_00f5abfc1gER11Ar_00f5abfc 00f5abfc

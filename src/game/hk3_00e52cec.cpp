// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e52cec { char m_bool; hkBool_00e52cec() {} hkBool_00e52cec(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e52cec { int m_finishing; };
struct hkThreadMemory_00e52cec { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e52cec* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e52cec { hkBaseObject_00e52cec() {} virtual ~hkBaseObject_00e52cec() ; virtual void __first_virtual(); };
struct hkReferencedObject_00e52cec : hkBaseObject_00e52cec {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00e52cec() : m_referenceCount(1) {} hkReferencedObject_00e52cec(const hkReferencedObject_00e52cec&) { m_referenceCount = 1; }
    hkReferencedObject_00e52cec(hkFinishLoadedObjectFlag_00e52cec) {}
    virtual ~hkReferencedObject_00e52cec() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e52cec* b = static_cast<hkReferencedObject_00e52cec*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e52cec* b = static_cast<hkReferencedObject_00e52cec*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e52cec> struct hkArray_00e52cec { T_00e52cec* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e52cec() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e52cec(hkFinishLoadedObjectFlag_00e52cec) {}
  ~hkArray_00e52cec() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e52cec), 24); }
  T_00e52cec& operator[](int i) { return m_data[i]; } const T_00e52cec& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e52cec* begin() { return m_data; }
  void pushBack(const T_00e52cec& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e52cec)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
 struct Ar_00e52cec { u16* d; int n; int c; void rs(int k) __asm__("fn_00c86620"); u16& ex() { if (n == (c & 0x3fffffff)) rs(sizeof(u16)); u16& r = d[n]; n++; return r; } void pb(const u16& v) { if (n == (c & 0x3fffffff)) rs(sizeof(u16)); d[n++] = v; } }; struct SM_00e52cec { u32 z[8]; hkArray_00e52cec<u8> m_32; void g(Ar_00e52cec& o) const; };
void SM_00e52cec::g(Ar_00e52cec& o) const { for (int i = 0; i < m_32.getSize(); i++) { if (m_32[i] != 255) o.pb((u16)i); } }
// as ._ZNK11SM_00e52cec1gER11Ar_00e52cec 00e52cec

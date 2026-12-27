// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cb96d8 { char m_bool; hkBool_00cb96d8() {} hkBool_00cb96d8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cb96d8 { int m_finishing; };
struct hkThreadMemory_00cb96d8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cb96d8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cb96d8 {  virtual ~hkBaseObject_00cb96d8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cb96d8 : hkBaseObject_00cb96d8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cb96d8() { m_referenceCount = 1; } 
    hkReferencedObject_00cb96d8(hkFinishLoadedObjectFlag_00cb96d8) {}
    virtual ~hkReferencedObject_00cb96d8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cb96d8* b = static_cast<hkReferencedObject_00cb96d8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cb96d8* b = static_cast<hkReferencedObject_00cb96d8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cb96d8> struct hkArray_00cb96d8 { T_00cb96d8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cb96d8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cb96d8(hkFinishLoadedObjectFlag_00cb96d8) {}
  ~hkArray_00cb96d8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cb96d8), 24); }
  T_00cb96d8& operator[](int i) { return m_data[i]; } const T_00cb96d8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cb96d8* begin() { return m_data; }
  void pushBack(const T_00cb96d8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cb96d8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Mp_00cb96d8 { struct E_00cb96d8 { unsigned long long k, v; }; E_00cb96d8* d; int n; int m; static bool eq(unsigned long long a, unsigned long long b) { return a == b; } void rz(int k) __asm__("fn_00cb9530"); u32 in(unsigned long long k, unsigned long long v); };
u32 Mp_00cb96d8::in(unsigned long long k, unsigned long long v) { if (n + n + 2 > m) rz(m + m + 2); int i = m & (((u32)k >> 4) * 0x9E3779B1); for (;;) { if (eq(k, (*(E_00cb96d8*)(i * (int)sizeof(E_00cb96d8) + (int)d)).k)) break; if (eq((*(E_00cb96d8*)(i * (int)sizeof(E_00cb96d8) + (int)d)).k, (unsigned long long)-1)) { (*(E_00cb96d8*)(i * (int)sizeof(E_00cb96d8) + (int)d)).k = k; d[i].v = v; n++; break; } i = m & (i + 1); } return i; }
// as ._ZN11Mp_00cb96d82inEyy 00cb96d8

// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fe56e8 { char m_bool; hkBool_00fe56e8() {} hkBool_00fe56e8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fe56e8 { int m_finishing; };
struct hkThreadMemory_00fe56e8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fe56e8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fe56e8 {  virtual ~hkBaseObject_00fe56e8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00fe56e8 : hkBaseObject_00fe56e8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00fe56e8() { m_referenceCount = 1; } 
    hkReferencedObject_00fe56e8(hkFinishLoadedObjectFlag_00fe56e8) {}
    virtual ~hkReferencedObject_00fe56e8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fe56e8* b = static_cast<hkReferencedObject_00fe56e8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fe56e8* b = static_cast<hkReferencedObject_00fe56e8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fe56e8> struct hkArray_00fe56e8 { T_00fe56e8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fe56e8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fe56e8(hkFinishLoadedObjectFlag_00fe56e8) {}
  ~hkArray_00fe56e8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fe56e8), 24); }
  T_00fe56e8& operator[](int i) { return m_data[i]; } const T_00fe56e8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fe56e8* begin() { return m_data; }
  void pushBack(const T_00fe56e8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fe56e8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" void* fn_00b90ec8(void* d, const void* s, int n); struct Sp_00fe56e8 { u32 z[2]; void* m_8; u32 y[12]; void* m_60; void* m_64; int m_68, m_72; u32 x; };
void f_00fe56e8(void* a, int n, void* b, void* c, int k, Sp_00fe56e8* o) { if (k > n) k = n; const int q = n / k; o->m_8 = c; o->m_60 = a; o->m_64 = b; o->m_68 = 0; o->m_72 = q; for (int i = 1; i < k; i++) { o[i] = o[0]; o[i].m_68 = i * q; o[i].m_72 = (i + 1) * q; } o[k - 1].m_72 = n; }
// as ._Z10f_00fe56e8PviS_S_iP11Sp_00fe56e8 00fe56e8

// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f7c2a8 { char m_bool; hkBool_00f7c2a8() {} hkBool_00f7c2a8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f7c2a8 { int m_finishing; };
struct hkThreadMemory_00f7c2a8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f7c2a8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f7c2a8 {  virtual ~hkBaseObject_00f7c2a8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f7c2a8 : hkBaseObject_00f7c2a8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f7c2a8() { m_referenceCount = 1; } 
    hkReferencedObject_00f7c2a8(hkFinishLoadedObjectFlag_00f7c2a8) {}
    virtual ~hkReferencedObject_00f7c2a8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f7c2a8* b = static_cast<hkReferencedObject_00f7c2a8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f7c2a8* b = static_cast<hkReferencedObject_00f7c2a8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f7c2a8> struct hkArray_00f7c2a8 { T_00f7c2a8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f7c2a8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f7c2a8(hkFinishLoadedObjectFlag_00f7c2a8) {}
  ~hkArray_00f7c2a8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f7c2a8), 24); }
  T_00f7c2a8& operator[](int i) { return m_data[i]; } const T_00f7c2a8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f7c2a8* begin() { return m_data; }
  void pushBack(const T_00f7c2a8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f7c2a8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct SK_00f7c2a8 { u32 z; const short* m_4; u32 y[2]; int m_16; __attribute__((always_inline)) void fw_m(int n, hkBool_00f7c2a8* p, char v) const; };
inline void SK_00f7c2a8::fw_m(int n, hkBool_00f7c2a8* p, char v)  const { for (int i = 0; i < n; i++) p[i] = false; hkBool_00f7c2a8& c = *(hkBool_00f7c2a8*)((u32)n + (u32)p); c = true; for (int i = n + 1; i < m_16; i++) { const int k = m_4[i]; p[i] = k >= 0 && p[k]; } c.m_bool = v; }
void f_00f7c2a8(const SK_00f7c2a8* self, s64 n, hkBool_00f7c2a8* p, char v) { (self)->fw_m((int)n, p, v); }
// as ._Z10f_00f7c2a8PK11SK_00f7c2a8xP15hkBool_00f7c2a8c 00f7c2a8

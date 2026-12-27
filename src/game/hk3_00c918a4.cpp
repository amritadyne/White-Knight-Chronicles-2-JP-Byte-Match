// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c918a4 { char m_bool; hkBool_00c918a4() {} hkBool_00c918a4(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c918a4 { int m_finishing; };
struct hkThreadMemory_00c918a4 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c918a4* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c918a4 {  virtual ~hkBaseObject_00c918a4() {} virtual void __first_virtual(); };
struct hkReferencedObject_00c918a4 : hkBaseObject_00c918a4 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00c918a4() { m_referenceCount = 1; } 
    hkReferencedObject_00c918a4(hkFinishLoadedObjectFlag_00c918a4) {}
    virtual ~hkReferencedObject_00c918a4() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c918a4* b = static_cast<hkReferencedObject_00c918a4*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c918a4* b = static_cast<hkReferencedObject_00c918a4*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c918a4> struct hkArray_00c918a4 { T_00c918a4* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c918a4() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c918a4(hkFinishLoadedObjectFlag_00c918a4) {}
  ~hkArray_00c918a4() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c918a4), 24); }
  T_00c918a4& operator[](int i) { return m_data[i]; } const T_00c918a4& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c918a4* begin() { return m_data; }
  void pushBack(const T_00c918a4& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c918a4)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Lk_00c918a4 { u32 a; int m_4; long long m_8; }; struct L1_00c918a4 { u32 z[3]; int m_12; u32 y[2]; Lk_00c918a4 m_24; u32 m_40; }; extern L1_00c918a4* g_01557414[]; extern __thread int tls_00c924ac_0 __attribute__((tls_model("local-exec"))); extern "C" { void fn_01057a48(Lk_00c918a4*); void fn_0105af28(u32*); } 
void f_00c918a4() { L1_00c918a4* m = g_01557414[0]; if (--m->m_12 <= 0) { tls_00c924ac_0 = 0; Lk_00c918a4& l = m->m_24; if (--l.m_4 == 0) { l.m_8 = -1; fn_01057a48(&l); fn_0105af28(&m->m_40); } } }
// as ._Z10f_00c918a4v 00c918a4

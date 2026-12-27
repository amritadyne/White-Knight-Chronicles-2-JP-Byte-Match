// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ef60ec { char m_bool; hkBool_00ef60ec() {} hkBool_00ef60ec(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ef60ec { int m_finishing; };
struct hkThreadMemory_00ef60ec { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ef60ec* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ef60ec {  virtual ~hkBaseObject_00ef60ec() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ef60ec : hkBaseObject_00ef60ec {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00ef60ec() { m_referenceCount = 1; } 
    hkReferencedObject_00ef60ec(hkFinishLoadedObjectFlag_00ef60ec) {}
    virtual ~hkReferencedObject_00ef60ec() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ef60ec* b = static_cast<hkReferencedObject_00ef60ec*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ef60ec* b = static_cast<hkReferencedObject_00ef60ec*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ef60ec> struct hkArray_00ef60ec { T_00ef60ec* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ef60ec() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ef60ec(hkFinishLoadedObjectFlag_00ef60ec) {}
  ~hkArray_00ef60ec() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ef60ec), 24); }
  T_00ef60ec& operator[](int i) { return m_data[i]; } const T_00ef60ec& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ef60ec* begin() { return m_data; }
  void pushBack(const T_00ef60ec& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ef60ec)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct SC_00ef60ec { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void ar(int c, const char* n, const void* p, int u, int a); }; extern "C" int fn_00cd9adc(int n); template <class T_00ef60ec> static inline void sa(SC_00ef60ec* c, const char* nm, const hkArray_00ef60ec<T_00ef60ec>& a) { if (a.m_capacityAndFlags >= 0) { int s = fn_00cd9adc((a.m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ef60ec)); c->ar(3, nm, a.m_data, a.m_size * sizeof(T_00ef60ec), s); } }struct E48_00ef60ec { u32 a[12]; }; struct CP_00ef60ec { u32 z[29]; hkArray_00ef60ec<E48_00ef60ec> m_116; hkArray_00ef60ec<void*> m_128, m_140, m_152; void cs(SC_00ef60ec* c) const; };
void CP_00ef60ec::cs(SC_00ef60ec* c) const { sa(c, "Manifold", m_116); sa(c, "OverlapsPntr", m_140); sa(c, "Manifold", m_152); sa(c, "ListnrPntr", m_128);  }
// as ._ZNK11CP_00ef60ec2csEP11SC_00ef60ec 00ef60ec

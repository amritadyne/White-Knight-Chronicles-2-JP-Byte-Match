// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cb89d4 { char m_bool; hkBool_00cb89d4() {} hkBool_00cb89d4(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cb89d4 { int m_finishing; };
struct hkThreadMemory_00cb89d4 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cb89d4* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cb89d4 { hkBaseObject_00cb89d4() {} virtual ~hkBaseObject_00cb89d4() ; virtual void __first_virtual(); };
struct hkReferencedObject_00cb89d4 : hkBaseObject_00cb89d4 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00cb89d4() { m_referenceCount = 1; } 
    hkReferencedObject_00cb89d4(hkFinishLoadedObjectFlag_00cb89d4) {}
    virtual ~hkReferencedObject_00cb89d4() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cb89d4* b = static_cast<hkReferencedObject_00cb89d4*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cb89d4* b = static_cast<hkReferencedObject_00cb89d4*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cb89d4> struct hkArray_00cb89d4 { T_00cb89d4* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cb89d4() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cb89d4(hkFinishLoadedObjectFlag_00cb89d4) {}
  ~hkArray_00cb89d4() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cb89d4), 24); }
  T_00cb89d4& operator[](int i) { return m_data[i]; } const T_00cb89d4& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cb89d4* begin() { return m_data; }
  void pushBack(const T_00cb89d4& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cb89d4)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
typedef long long K; typedef long long W; struct Mp_00cb89d4 { struct E_00cb89d4 { K k; W v; }; E_00cb89d4* m_e; int m_n; int m_h; W g(K k, W d) const; };
W Mp_00cb89d4::g(K k, W d) const { const int h = m_h; int i = h & int((u32(k) >> 4) * 2654435761u); for (; m_e[i].k != -1; i = h & (i + 1)) { if (m_e[i].k == k) return m_e[i].v; } return d; }
// as ._ZNK11Mp_00cb89d41gExx 00cb89d4

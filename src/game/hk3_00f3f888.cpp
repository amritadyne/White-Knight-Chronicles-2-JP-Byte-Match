// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f3f888 { char m_bool; hkBool_00f3f888() {} hkBool_00f3f888(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f3f888 { int m_finishing; };
struct hkThreadMemory_00f3f888 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f3f888* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f3f888 {  virtual ~hkBaseObject_00f3f888() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f3f888 : hkBaseObject_00f3f888 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f3f888() { m_referenceCount = 1; } 
    hkReferencedObject_00f3f888(hkFinishLoadedObjectFlag_00f3f888) {}
    virtual ~hkReferencedObject_00f3f888() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f3f888* b = static_cast<hkReferencedObject_00f3f888*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f3f888* b = static_cast<hkReferencedObject_00f3f888*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f3f888> struct hkArray_00f3f888 { T_00f3f888* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f3f888() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f3f888(hkFinishLoadedObjectFlag_00f3f888) {}
  ~hkArray_00f3f888() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f3f888), 24); }
  T_00f3f888& operator[](int i) { return m_data[i]; } const T_00f3f888& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f3f888* begin() { return m_data; }
  void pushBack(const T_00f3f888& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f3f888)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Pj_00f3f888 { u32 z[3]; u8 m_12; }; struct PG_00f3f888 { u32 z[11]; hkArray_00f3f888<Pj_00f3f888*> m_44; Pj_00f3f888* g(); };
Pj_00f3f888* PG_00f3f888::g() { for (int i = 0; i < m_44.getSize(); i++) { if (!(m_44[i]->m_12 & 1)) return m_44[i]; } return 0; }
// as ._ZN11PG_00f3f8881gEv 00f3f888

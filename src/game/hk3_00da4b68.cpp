// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00da4b68 { char m_bool; hkBool_00da4b68() {} hkBool_00da4b68(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00da4b68 { int m_finishing; };
struct hkThreadMemory_00da4b68 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00da4b68* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00da4b68 {  virtual ~hkBaseObject_00da4b68() {} virtual void __first_virtual(); };
struct hkReferencedObject_00da4b68 : hkBaseObject_00da4b68 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00da4b68() { m_referenceCount = 1; } 
    hkReferencedObject_00da4b68(hkFinishLoadedObjectFlag_00da4b68) {}
    virtual ~hkReferencedObject_00da4b68() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00da4b68* b = static_cast<hkReferencedObject_00da4b68*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00da4b68* b = static_cast<hkReferencedObject_00da4b68*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00da4b68> struct hkArray_00da4b68 { T_00da4b68* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00da4b68() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00da4b68(hkFinishLoadedObjectFlag_00da4b68) {}
  ~hkArray_00da4b68() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00da4b68), 24); }
  T_00da4b68& operator[](int i) { return m_data[i]; } const T_00da4b68& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00da4b68* begin() { return m_data; }
  void pushBack(const T_00da4b68& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00da4b68)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ag_00da4b68 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void c(void* d); }; struct En_00da4b68 { u32 a, b; Ag_00da4b68* m_8; }; struct BA_00da4b68 { virtual ~BA_00da4b68(); u32 z[2]; hkArray_00da4b68<En_00da4b68> m_12; void c(void* d); };
void BA_00da4b68::c(void* d) { hkArray_00da4b68<En_00da4b68>& a = m_12; En_00da4b68* p = a.m_data; En_00da4b68* e = p + a.m_size; for (; p != e; p++) if (p->m_8) p->m_8->c(d); delete this; }
// as ._ZN11BA_00da4b681cEPv 00da4b68

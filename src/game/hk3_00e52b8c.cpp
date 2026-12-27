// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e52b8c { char m_bool; hkBool_00e52b8c() {} hkBool_00e52b8c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e52b8c { int m_finishing; };
struct hkThreadMemory_00e52b8c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e52b8c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e52b8c {  virtual ~hkBaseObject_00e52b8c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e52b8c : hkBaseObject_00e52b8c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e52b8c() { m_referenceCount = 1; } 
    hkReferencedObject_00e52b8c(hkFinishLoadedObjectFlag_00e52b8c) {}
    virtual ~hkReferencedObject_00e52b8c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e52b8c* b = static_cast<hkReferencedObject_00e52b8c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e52b8c* b = static_cast<hkReferencedObject_00e52b8c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e52b8c> struct hkArray_00e52b8c { T_00e52b8c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e52b8c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e52b8c(hkFinishLoadedObjectFlag_00e52b8c) {}
  ~hkArray_00e52b8c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e52b8c), 24); }
  T_00e52b8c& operator[](int i) { return m_data[i]; } const T_00e52b8c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e52b8c* begin() { return m_data; }
  void pushBack(const T_00e52b8c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e52b8c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct SC_00e52b8c { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void ar(int c, const char* n, const void* p, int u, int a); virtual void be(const char* n); virtual void en(); void ch(const char* n, const void* p, int s, int t) __asm__("._ZN11SC_00cd9fa01aEPKcPKvii"); }; extern "C" int fn_00cd9adc(int n); template <class T_00e52b8c> static inline void sa(SC_00e52b8c* c, const char* nm, const hkArray_00e52b8c<T_00e52b8c>& a) { if (a.m_capacityAndFlags >= 0) { int s = fn_00cd9adc((a.m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e52b8c)); c->ar(3, nm, a.m_data, a.m_size * sizeof(T_00e52b8c), s); } } struct At_00e52b8c { u16 a, m_2; }; struct CM_00e52b8c { u32 z[8]; hkArray_00e52b8c<u8> m_32; u32 y[4]; At_00e52b8c* m_60; void s(SC_00e52b8c* c) const; };
void CM_00e52b8c::s(SC_00e52b8c* c) const { c->be("hkpSimpleConstraintContactMgr"); c->ch("ContactAtom", m_60, m_60->m_2, 0); sa(c, "ContactIds", m_32); c->en(); }
// as ._ZNK11CM_00e52b8c1sEP11SC_00e52b8c 00e52b8c

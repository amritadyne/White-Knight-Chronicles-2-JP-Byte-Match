// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cbac38 { char m_bool; hkBool_00cbac38() {} hkBool_00cbac38(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cbac38 { int m_finishing; };
struct hkThreadMemory_00cbac38 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cbac38* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cbac38 {  virtual ~hkBaseObject_00cbac38() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cbac38 : hkBaseObject_00cbac38 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cbac38() { m_referenceCount = 1; } 
    hkReferencedObject_00cbac38(hkFinishLoadedObjectFlag_00cbac38) {}
    virtual ~hkReferencedObject_00cbac38() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cbac38* b = static_cast<hkReferencedObject_00cbac38*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cbac38* b = static_cast<hkReferencedObject_00cbac38*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cbac38> struct hkArray_00cbac38 { T_00cbac38* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cbac38() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cbac38(hkFinishLoadedObjectFlag_00cbac38) {}
  ~hkArray_00cbac38() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cbac38), 24); }
  T_00cbac38& operator[](int i) { return m_data[i]; } const T_00cbac38& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cbac38* begin() { return m_data; }
  void pushBack(const T_00cbac38& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cbac38)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Cl_00cbac38 { hkBool_00cbac38 hv() const __asm__("fn_00c931ac"); }; struct Wr_00cbac38 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void a(const char* n, const void* p, int k, int j); virtual void b(const Cl_00cbac38* c, const char* n, const void* p); const Cl_00cbac38* cl(const void* p) __asm__("fn_00cd9a28"); }; static inline void g(const void* p, const Cl_00cbac38& c, Wr_00cbac38& w) { if (p) { if (c.hv()) w.a(0, p, 1, 1); else w.b(&c, 0, p); } }
void f_00cbac38(const void* p, Wr_00cbac38& w) { const Cl_00cbac38* c = w.cl(p); if (c) g(p, *c, w); }
// as ._Z10f_00cbac38PKvR11Wr_00cbac38 00cbac38

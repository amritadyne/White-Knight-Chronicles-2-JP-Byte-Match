// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dff708 { char m_bool; hkBool_00dff708() {} hkBool_00dff708(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dff708 { int m_finishing; };
struct hkThreadMemory_00dff708 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dff708* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dff708 {  virtual ~hkBaseObject_00dff708() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dff708 : hkBaseObject_00dff708 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dff708() { m_referenceCount = 1; } 
    hkReferencedObject_00dff708(hkFinishLoadedObjectFlag_00dff708) {}
    virtual ~hkReferencedObject_00dff708() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dff708* b = static_cast<hkReferencedObject_00dff708*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dff708* b = static_cast<hkReferencedObject_00dff708*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dff708> struct hkArray_00dff708 { T_00dff708* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dff708() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dff708(hkFinishLoadedObjectFlag_00dff708) {}
  ~hkArray_00dff708() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dff708), 24); }
  T_00dff708& operator[](int i) { return m_data[i]; } const T_00dff708& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dff708* begin() { return m_data; }
  void pushBack(const T_00dff708& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dff708)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ov_00dff708; struct AP_00dff708; struct Ev_00dff708 { AP_00dff708* a; Ov_00dff708* o; int m_8; Ev_00dff708(AP_00dff708* p, Ov_00dff708* q) : a(p), o(q), m_8(0) {} }; struct Ls_00dff708 { virtual void ad(const Ev_00dff708& e); }; static inline void pb(hkArray_00dff708<Ov_00dff708*>& a, Ov_00dff708* c) { if (a.m_size == (a.m_capacityAndFlags & 0x3fffffff)) fn_00c86620(&a, 4); a.m_data[a.m_size++] = c; } struct AP_00dff708 { u32 z[34]; hkArray_00dff708<Ls_00dff708*> m_136; u32 y[11]; hkArray_00dff708<Ov_00dff708*> m_192; hkBool_00dff708 m_204; void fi(Ev_00dff708& e) { const int n = m_136.getSize(); for (int i = 0; i < n; i++) { Ls_00dff708* l = m_136[n - 1 - i]; if (l) l->ad(e); } } void al(Ov_00dff708* o); };
void AP_00dff708::al(Ov_00dff708* o) { Ev_00dff708 e(this, o); fi(e); if (e.m_8 == 0) { pb(m_192, o); m_204 = true; } }
// as ._ZN11AP_00dff7082alEP11Ov_00dff708 00dff708

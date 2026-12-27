// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d83c48 { char m_bool; hkBool_00d83c48() {} hkBool_00d83c48(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d83c48 { int m_finishing; };
struct hkThreadMemory_00d83c48 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d83c48* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d83c48 {  virtual ~hkBaseObject_00d83c48() ; virtual void __first_virtual(); };
struct hkReferencedObject_00d83c48 : hkBaseObject_00d83c48 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d83c48() { m_referenceCount = 1; } hkReferencedObject_00d83c48(const hkReferencedObject_00d83c48&) { m_referenceCount = 1; }
    hkReferencedObject_00d83c48(hkFinishLoadedObjectFlag_00d83c48) {}
    virtual ~hkReferencedObject_00d83c48() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d83c48* b = static_cast<hkReferencedObject_00d83c48*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d83c48* b = static_cast<hkReferencedObject_00d83c48*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d83c48> struct hkArray_00d83c48 { T_00d83c48* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d83c48() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d83c48(hkFinishLoadedObjectFlag_00d83c48) {}
  ~hkArray_00d83c48() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d83c48), 24); }
  T_00d83c48& operator[](int i) { return m_data[i]; } const T_00d83c48& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d83c48* begin() { return m_data; }
  void pushBack(const T_00d83c48& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d83c48)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Pt_00d83c48 { u32 a[16]; }; struct TM2_00d83c48 { void* al(int n, int c) __asm__("fn_00c8fe78"); void fr(void* p) __asm__("fn_00c90708"); }; struct EM_00d83c48 { u32 z[47]; u8 y; hkBool_00d83c48 m_189; u8 x[2]; Pt_00d83c48* m_192; int m_196; Pt_00d83c48* e(); }; static inline void cp(u32* d, const u32* s, int n) { for (int i = 0; i < n; i++) d[i] = s[i]; }
Pt_00d83c48* EM_00d83c48::e() { const int k = 1 + m_196; Pt_00d83c48* p = (Pt_00d83c48*)((TM2_00d83c48*)TM)->al(k << 6, 38); cp((u32*)p, (const u32*)m_192, m_196 * (int)(sizeof(Pt_00d83c48) / 4)); if (m_189) ((TM2_00d83c48*)TM)->fr(m_192); m_196++; m_192 = p; m_189 = true; return &m_192[m_196 - 1]; }
// as ._ZN11EM_00d83c481eEv 00d83c48

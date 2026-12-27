// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ca9b80 { char m_bool; hkBool_00ca9b80() {} hkBool_00ca9b80(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ca9b80 { int m_finishing; };
struct hkThreadMemory_00ca9b80 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ca9b80* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ca9b80 { hkBaseObject_00ca9b80() { }  hkBaseObject_00ca9b80(int) {} virtual ~hkBaseObject_00ca9b80() ; virtual void __first_virtual(); };
struct hkReferencedObject_00ca9b80 : hkBaseObject_00ca9b80 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00ca9b80() : m_referenceCount(1) {} hkReferencedObject_00ca9b80(const hkReferencedObject_00ca9b80&) { m_referenceCount = 1; }
    hkReferencedObject_00ca9b80(hkFinishLoadedObjectFlag_00ca9b80) {}
    virtual ~hkReferencedObject_00ca9b80() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ca9b80* b = static_cast<hkReferencedObject_00ca9b80*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ca9b80* b = static_cast<hkReferencedObject_00ca9b80*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ca9b80> struct hkArray_00ca9b80 { T_00ca9b80* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ca9b80() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ca9b80(hkFinishLoadedObjectFlag_00ca9b80) {}
  ~hkArray_00ca9b80() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ca9b80), 24); }
  T_00ca9b80& operator[](int i) { return m_data[i]; } const T_00ca9b80& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ca9b80* begin() { return m_data; }
  void pushBack(const T_00ca9b80& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ca9b80)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
 struct Jb_00ca9b80 { void* a; u32 b; u32 c; u32 d; }; struct Qu_00ca9b80 { u32 gn() __asm__("fn_00c972bc"); void ad(const Jb_00ca9b80* j, void* w) __asm__("fn_00c97770"); }; extern "C" { void* fn_00cabcd0(void* q); void* fn_00caa640(void* q, void* t); } struct TP_00ca9b80 { u32 z[2]; Qu_00ca9b80* m_8; u32 y; int m_16; hkBool_00ca9b80 m_20; u32 m_24, m_28; void* m_32; u32 m_36[6]; void a(void* q, void* t); };
void TP_00ca9b80::a(void* q, void* t) { m_20 = true; m_32 = q; Jb_00ca9b80 j; j.a = q; void* w; if ((int)t == 9) w = fn_00cabcd0(q); else w = fn_00caa640(q, t); for (int i = 0; i < m_16; i++) { j.b = m_36[i]; j.c = m_28; j.d = m_8->gn(); m_8->ad(&j, w); } }
// as ._ZN11TP_00ca9b801aEPvS0_ 00ca9b80

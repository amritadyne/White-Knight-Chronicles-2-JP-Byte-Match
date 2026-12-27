// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fdf104 { char m_bool; hkBool_00fdf104() {} hkBool_00fdf104(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fdf104 { int m_finishing; };
struct hkThreadMemory_00fdf104 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fdf104* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fdf104 { hkBaseObject_00fdf104() { }  hkBaseObject_00fdf104(int) {} virtual ~hkBaseObject_00fdf104() {} virtual void __first_virtual(); };
struct hkReferencedObject_00fdf104 : hkBaseObject_00fdf104 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00fdf104() { m_referenceCount = 1; } 
    hkReferencedObject_00fdf104(hkFinishLoadedObjectFlag_00fdf104) {}
    virtual ~hkReferencedObject_00fdf104() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fdf104* b = static_cast<hkReferencedObject_00fdf104*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fdf104* b = static_cast<hkReferencedObject_00fdf104*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fdf104> struct hkArray_00fdf104 { T_00fdf104* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fdf104() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fdf104(hkFinishLoadedObjectFlag_00fdf104) {}
  ~hkArray_00fdf104() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fdf104), 24); }
  T_00fdf104& operator[](int i) { return m_data[i]; } const T_00fdf104& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fdf104* begin() { return m_data; }
  void pushBack(const T_00fdf104& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fdf104)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" { void fn_00fdf988(); void fn_00fdfc90(); void fn_00fe0b80(); void fn_00fe06b8(); void fn_00fe11f0(); void fn_00fdf7b0(); void fn_00fdef38(); void fn_00fdf1b0(); extern const u32 lbl_01261d90[]; } typedef void (*Fp)(); extern Fp g_t[6] __asm__("lbl_0157f414"); struct Hs_00fdf104 { Fp* p; int n; Fp a, b; }; extern "C" void fn_01057794(void* q, int k, Hs_00fdf104 h); extern "C" void fn_010577a4(void* q, int k, const u32* t);
void f_00fdf104(void* q) { Hs_00fdf104 h; h.a = fn_00fdef38; h.b = fn_00fdf1b0; h.p = g_t; h.n = 7; g_t[3] = fn_00fe06b8; g_t[4] = fn_00fe11f0; g_t[0] = fn_00fdf988; g_t[1] = fn_00fdfc90; g_t[2] = fn_00fe0b80; g_t[5] = fn_00fdf7b0; fn_01057794(q, 2, h); fn_010577a4(q, 2, lbl_01261d90); }
// as ._Z10f_00fdf104Pv 00fdf104

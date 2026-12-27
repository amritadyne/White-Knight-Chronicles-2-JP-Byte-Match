// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e06874 { char m_bool; hkBool_00e06874() {} hkBool_00e06874(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e06874 { int m_finishing; };
struct hkThreadMemory_00e06874 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e06874* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e06874 { hkBaseObject_00e06874() {} virtual ~hkBaseObject_00e06874() ; virtual void __first_virtual(); };
struct hkReferencedObject_00e06874 : hkBaseObject_00e06874 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00e06874() { m_referenceCount = 1; } 
    hkReferencedObject_00e06874(hkFinishLoadedObjectFlag_00e06874) {}
    virtual ~hkReferencedObject_00e06874() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e06874* b = static_cast<hkReferencedObject_00e06874*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e06874* b = static_cast<hkReferencedObject_00e06874*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e06874> struct hkArray_00e06874 { T_00e06874* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e06874() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e06874(hkFinishLoadedObjectFlag_00e06874) {}
  ~hkArray_00e06874() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e06874), 24); }
  T_00e06874& operator[](int i) { return m_data[i]; } const T_00e06874& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e06874* begin() { return m_data; }
  void pushBack(const T_00e06874& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e06874)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
typedef void (*Fn)(); struct Q2_00e06874 { Fn* a; int n; Fn b, c; Q2_00e06874(Fn* a_, int n_, Fn b_, Fn c_) { b = b_; c = c_; a = a_; n = n_; } }; struct Wp_00e06874 { u32 z[31]; int m_124; }; extern Fn lbl_0157d120[16]; extern "C" { void fn_00e2af24(); void fn_00e29c60(); void fn_00e2a6f8(); extern const u32 lbl_01282780[]; extern const u32 lbl_0123cc80[]; void fn_00cabea8(Wp_00e06874* w, int a, int b, int c); void fn_00caa71c(Wp_00e06874* w, int k, Q2_00e06874 q); void fn_00caa628(Wp_00e06874* w, int k, const u32* p); void fn_01056c64(Wp_00e06874* w); void fn_01056c74(Wp_00e06874* w); }
void f_00e06874(Wp_00e06874& w) { for (int i = 0; i < 16; i++) lbl_0157d120[i] = fn_00e2af24; if (w.m_124 < 2) w.m_124 = 2; fn_00cabea8(&w, 0, 12, 1); { Q2_00e06874 q(lbl_0157d120, 16, fn_00e2a6f8, fn_00e29c60); fn_00caa71c(&w, 0, q); } { Q2_00e06874 q(lbl_0157d120, 16, fn_00e2a6f8, fn_00e29c60); fn_00caa71c(&w, 1, q); } fn_00caa628(&w, 0, lbl_01282780); fn_00caa628(&w, 1, lbl_0123cc80); fn_01056c64(&w); fn_01056c74(&w); }
// as ._Z10f_00e06874R11Wp_00e06874 00e06874

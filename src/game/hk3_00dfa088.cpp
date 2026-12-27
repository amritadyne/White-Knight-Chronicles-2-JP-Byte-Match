// flags: -O3 -fno-strict-aliasing -fno-exceptions
// Statement order and structure after fnv_decomp (https://github.com/momusdigital/fnv_decomp, CC0), a decompilation that contains Havok.
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dfa088 { char m_bool; hkBool_00dfa088() {} hkBool_00dfa088(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dfa088 { int m_finishing; };
struct hkThreadMemory_00dfa088 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dfa088* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dfa088 { virtual ~hkBaseObject_00dfa088() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dfa088 : hkBaseObject_00dfa088 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dfa088() { m_referenceCount = 1; }
    hkReferencedObject_00dfa088(hkFinishLoadedObjectFlag_00dfa088) {}
    virtual ~hkReferencedObject_00dfa088() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dfa088* b = static_cast<hkReferencedObject_00dfa088*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dfa088* b = static_cast<hkReferencedObject_00dfa088*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dfa088> struct hkArray_00dfa088 { T_00dfa088* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dfa088() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dfa088(hkFinishLoadedObjectFlag_00dfa088) {}
  ~hkArray_00dfa088() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dfa088), 24); }
  T_00dfa088& operator[](int i) { return m_data[i]; } const T_00dfa088& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dfa088* begin() { return m_data; }
  void pushBack(const T_00dfa088& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dfa088)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkVector4_00dfa088 { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } void zero2() { V4 z = {0,0,0,0}; q = z; } float& operator()(int i) { return ((float*)&q)[i]; }  };
extern const V4 kId; struct M3_00dfa088 { hkVector4_00dfa088 c0, c1, c2; float& operator()(int r, int c) { return (&c0)[c](r); } hkVector4_00dfa088& col(int i) { return (&c0)[i]; } void setId() { col(0).zero(); col(1).zero(); col(2).zero(); (*this)(0, 0) = 1.0f; (*this)(1, 1) = 1.0f; (*this)(2, 2) = 1.0f; } };
struct CI_00dfa088 { u32 a0; void* a4; void* a8; s8 a12; u16 a14; hkVector4_00dfa088 pos, rot, lv, av; M3_00dfa088 in; hkVector4_00dfa088 com; float mass, ld, ad, a156, fr, re, mlv, mav, pen; u8 a180, a181; s8 a182, a183; s8 a184, a185, a186; CI_00dfa088(); };
CI_00dfa088::CI_00dfa088() { pos.zero(); rot.q = kId; lv.zero(); av.zero(); in.setId(); com.zero(); mass = 1.0f; mlv = 200.0f; ld = 0; ad = 0.05f; a156 = 1.0f; fr = 0.5f; re = 0.4f; a180 = 1; a181 = 1; mav = 200.0f; pen = -1.0f; a182 = 2; a183 = -1; a12 = 1; a14 = 0xffff; a0 = 0; a4 = 0; a8 = 0; a184 = false; a185 = false; a186 = false; }
// as ._ZN11CI_00dfa088C1Ev 00dfa088
// as ._ZN11CI_00dfa088C2Ev 00dfa174

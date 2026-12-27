// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c947a8 { char m_bool; hkBool_00c947a8() {} hkBool_00c947a8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c947a8 { int m_finishing; };
struct hkThreadMemory_00c947a8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c947a8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c947a8 {  virtual ~hkBaseObject_00c947a8() {} virtual void __first_virtual(); };
struct hkReferencedObject_L0_00c947a8 : hkBaseObject_00c947a8 { virtual ~hkReferencedObject_L0_00c947a8() {} }; struct hkReferencedObject_00c947a8 : hkReferencedObject_L0_00c947a8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00c947a8() { m_referenceCount = 1; } 
    hkReferencedObject_00c947a8(hkFinishLoadedObjectFlag_00c947a8) {}
    virtual ~hkReferencedObject_00c947a8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c947a8* b = static_cast<hkReferencedObject_00c947a8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c947a8* b = static_cast<hkReferencedObject_00c947a8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c947a8> struct hkArray_00c947a8 { T_00c947a8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c947a8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c947a8(hkFinishLoadedObjectFlag_00c947a8) {}
  ~hkArray_00c947a8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c947a8), 24); }
  T_00c947a8& operator[](int i) { return m_data[i]; } const T_00c947a8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c947a8* begin() { return m_data; }
  void pushBack(const T_00c947a8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c947a8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct SW_00c947a8 : hkReferencedObject_00c947a8 { }; struct W1_00c947a8 : hkReferencedObject_00c947a8 { u32 y; W1_00c947a8(int c) __asm__("._ZN15unk_00ca8f78_a0C2Ei"); u32 cr() const __asm__("fn_00ca90b8"); }; struct OA_00c947a8 { u32 y[4]; OA_00c947a8(W1_00c947a8* w, int b) __asm__("fn_00c9f23c"); ~OA_00c947a8() __asm__("._ZN12hkd_00c9f8acD2Ev"); void wr(const char* p, int n) __asm__("fn_00c9f170"); void w32(int v) __asm__("._ZN11OA_00c9fc281wEi"); }; extern "C" int fn_00c86adc(const char* s); struct It_00c947a8 { int v; const char* n; }; struct CE_00c947a8 { const char* m_0; const It_00c947a8* m_4; int m_8; u32 sg() const; };
u32 CE_00c947a8::sg() const { W1_00c947a8 w(0); { OA_00c947a8 a(&w, 1); a.wr(m_0, fn_00c86adc(m_0)); const int n = m_8; for (int i = 0; i < n; i++) { const It_00c947a8& t = m_4[i]; a.wr(t.n, fn_00c86adc(t.n)); a.w32(t.v); } a.w32(n); } return w.cr(); }
// as ._ZNK11CE_00c947a82sgEv 00c947a8

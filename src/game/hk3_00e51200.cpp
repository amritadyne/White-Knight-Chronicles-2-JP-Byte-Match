// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e51200 { char m_bool; hkBool_00e51200() {} hkBool_00e51200(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e51200 { int m_finishing; };
struct hkThreadMemory_00e51200 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e51200* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e51200 {  virtual ~hkBaseObject_00e51200() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e51200 : hkBaseObject_00e51200 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e51200() { m_referenceCount = 1; } 
    hkReferencedObject_00e51200(hkFinishLoadedObjectFlag_00e51200) {}
    virtual ~hkReferencedObject_00e51200() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e51200* b = static_cast<hkReferencedObject_00e51200*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e51200* b = static_cast<hkReferencedObject_00e51200*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e51200> struct hkArray_00e51200 { T_00e51200* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e51200() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e51200(hkFinishLoadedObjectFlag_00e51200) {}
  ~hkArray_00e51200() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e51200), 24); }
  T_00e51200& operator[](int i) { return m_data[i]; } const T_00e51200& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e51200* begin() { return m_data; }
  void pushBack(const T_00e51200& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e51200)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ev_00e51200; struct Wd_00e51200 { void c(const Ev_00e51200* e) __asm__("fn_00e3a500"); }; struct Bd_00e51200 { u32 z[2]; Wd_00e51200* m_8; u32 y; u32 m_16; u8 x[496]; u16 m_516; void c(const Ev_00e51200* e) __asm__("fn_00dfcc38"); }; struct Cp_00e51200 { u32 z; float m_4; u32 y; Bd_00e51200* m_12; Bd_00e51200* m_16; u32 x[3]; u32 m_32[8]; u32 m_64; }; struct Ev_00e51200 { const void* a; const void* b; u32 c; const void* d; const void* e; float f; float g; u32 h; u32 i; Ev_00e51200(const Cp_00e51200& c, float t) : a(&c.m_12->m_16), b(&c.m_16->m_16), d(c.m_32), e(&c.m_64), f(t), g(c.m_4), h(0), i(0) {} };
void f_00e51200(void*, const Cp_00e51200& c, float t) { Ev_00e51200 e(c, t); c.m_12->m_8->c(&e); if (c.m_12->m_516) c.m_12->c(&e); if (c.m_16->m_516) c.m_16->c(&e); }
// as ._Z10f_00e51200PvRK11Cp_00e51200f 00e51200

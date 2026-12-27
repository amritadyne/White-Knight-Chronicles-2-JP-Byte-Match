// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d95984 { char m_bool; hkBool_00d95984() {} hkBool_00d95984(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d95984 { int m_finishing; };
struct hkThreadMemory_00d95984 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d95984* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d95984 {  virtual ~hkBaseObject_00d95984() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d95984 : hkBaseObject_00d95984 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d95984() { m_referenceCount = 1; } 
    hkReferencedObject_00d95984(hkFinishLoadedObjectFlag_00d95984) {}
    virtual ~hkReferencedObject_00d95984() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d95984* b = static_cast<hkReferencedObject_00d95984*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d95984* b = static_cast<hkReferencedObject_00d95984*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d95984> struct hkArray_00d95984 { T_00d95984* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d95984() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d95984(hkFinishLoadedObjectFlag_00d95984) {}
  ~hkArray_00d95984() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d95984), 24); }
  T_00d95984& operator[](int i) { return m_data[i]; } const T_00d95984& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d95984* begin() { return m_data; }
  void pushBack(const T_00d95984& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d95984)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Sp_00d95984 { u32 a[14]; }; extern const u32 g_0157a584; struct SC_00d95984 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void ar(int c, const char* n, const void* p, int u, int a); }; extern "C" int fn_00cd9adc(int n); template <class T_00d95984> static inline void sa(SC_00d95984* c, const char* nm, const hkArray_00d95984<T_00d95984>& a) { if (a.m_capacityAndFlags >= 0) { int s = fn_00cd9adc((a.m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d95984)); c->ar(3, nm, a.m_data, a.m_size * sizeof(T_00d95984), s); } } struct Ph_00d95984 { u32 z[13]; void cc(SC_00d95984* c, const u32* k) const __asm__("fn_00d80ec4"); }; struct SP_00d95984 : Ph_00d95984 { hkArray_00d95984<Sp_00d95984> m_52; void c(SC_00d95984* c) const; };
void SP_00d95984::c(SC_00d95984* c) const { sa(c, "SubParts", m_52); Ph_00d95984::cc(c, &g_0157a584); }
// as ._ZNK11SP_00d959841cEP11SC_00d95984 00d95984

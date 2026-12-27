// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d75d60 { char m_bool; hkBool_00d75d60() {} hkBool_00d75d60(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d75d60 { int m_finishing; };
struct hkThreadMemory_00d75d60 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d75d60* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d75d60 { hkBaseObject_00d75d60() { }  hkBaseObject_00d75d60(int) {} virtual ~hkBaseObject_00d75d60() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d75d60 : hkBaseObject_00d75d60 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00d75d60() { m_referenceCount = 1; } 
    hkReferencedObject_00d75d60(hkFinishLoadedObjectFlag_00d75d60) {}
    virtual ~hkReferencedObject_00d75d60() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d75d60* b = static_cast<hkReferencedObject_00d75d60*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d75d60* b = static_cast<hkReferencedObject_00d75d60*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d75d60> struct hkArray_00d75d60 { T_00d75d60* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d75d60() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d75d60(hkFinishLoadedObjectFlag_00d75d60) {}
  ~hkArray_00d75d60() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d75d60), 24); }
  T_00d75d60& operator[](int i) { return m_data[i]; } const T_00d75d60& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d75d60* begin() { return m_data; }
  void pushBack(const T_00d75d60& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d75d60)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ar0_00d75d60 { void re(int k, int s) __asm__("fn_00c86700"); }; struct Au_00d75d60 : Ar0_00d75d60 { u32* d; int n; int c; int cp() const { return c & 0x3fffffff; } void rs(int k) { if (k > cp()) { int q = 2 * cp(); if (k >= q) q = k; re(q, 4); } } u32* ex(int k) { const int z = n; rs(z + k); n = z + k; return d + z; } }; extern "C" void fn_00c86d2c(void*, const void*, int); 
void f_00d75d60(int ty, const u32* s, int n, int o, Au_00d75d60& a) { switch (ty) { case 3: { u32* d = a.ex(n); if (!o) { fn_00c86d2c(d, s, n * 4); break; } for (int i = 0; i < n; i++) d[i] = o + s[i]; break; } case 4: { u32* d = a.ex((n - 2) * 3); for (int i = 2; i < n; i++) { *d++ = s[i-2] + o; if ((i & 1) == 0) { *d++ = s[i-1] + o; *d++ = s[i] + o; } else { *d++ = s[i] + o; *d++ = s[i-1] + o; } } break; } } }
// as ._Z10f_00d75d60iPKjiiR11Au_00d75d60 00d75d60

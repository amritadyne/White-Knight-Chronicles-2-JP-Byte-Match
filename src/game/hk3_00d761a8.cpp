// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d761a8 { char m_bool; hkBool_00d761a8() {} hkBool_00d761a8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d761a8 { int m_finishing; };
struct hkThreadMemory_00d761a8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d761a8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d761a8 { hkBaseObject_00d761a8() {} virtual ~hkBaseObject_00d761a8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d761a8 : hkBaseObject_00d761a8 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d761a8() { m_referenceCount = 1; } 
    hkReferencedObject_00d761a8(hkFinishLoadedObjectFlag_00d761a8) {}
    virtual ~hkReferencedObject_00d761a8() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d761a8* b = static_cast<hkReferencedObject_00d761a8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d761a8* b = static_cast<hkReferencedObject_00d761a8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d761a8> struct hkArray_00d761a8 { T_00d761a8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d761a8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d761a8(hkFinishLoadedObjectFlag_00d761a8) {}
  ~hkArray_00d761a8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d761a8), 24); }
  T_00d761a8& operator[](int i) { return m_data[i]; } const T_00d761a8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d761a8* begin() { return m_data; }
  void pushBack(const T_00d761a8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d761a8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ar0_00d761a8 { void re(int k, int s) __asm__("fn_00c86700"); }; struct Au_00d761a8 : Ar0_00d761a8 { u16* d; int n; int c; int cp() const { return c & 0x3fffffff; } void rs(int k) { if (k > cp()) { const int q = k < 2 * cp() ? 2 * cp() : k; re(q, 2); } } u16* ex(int k) { const int z = n; const int w = z + k; rs(w); n = w; return d + z; } }; extern "C" void fn_00c86d2c(void*, const void*, int); 
void f_00d761a8(int ty, const u16* s, int n, int o, Au_00d761a8& a) { switch (ty) { case 3: { u16* d = a.ex(n); if (!o) { fn_00c86d2c(d, s, n * 2); break; } for (int i = 0; i < n; i++) d[i] = s[i] + o; break; } case 4: { u16* d = a.ex((n - 2) * 3); for (int i = 2; i < n; i++) { *d++ = s[i-2] + o; if ((i & 1) == 0) { *d++ = s[i-1] + o; *d++ = s[i] + o; } else { *d++ = s[i] + o; *d++ = s[i-1] + o; } } break; } } }
// as ._Z10f_00d761a8iPKtiiR11Au_00d761a8 00d761a8

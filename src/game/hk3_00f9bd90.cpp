// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f9bd90 { char m_bool; hkBool_00f9bd90() {} hkBool_00f9bd90(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f9bd90 { int m_finishing; };
struct hkThreadMemory_00f9bd90 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f9bd90* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f9bd90 { hkBaseObject_00f9bd90() { }  hkBaseObject_00f9bd90(int) {} virtual ~hkBaseObject_00f9bd90() ; virtual void __first_virtual(); };
struct hkReferencedObject_00f9bd90 : hkBaseObject_00f9bd90 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00f9bd90() : m_referenceCount(1) {} hkReferencedObject_00f9bd90(const hkReferencedObject_00f9bd90&) { m_referenceCount = 1; }
    hkReferencedObject_00f9bd90(hkFinishLoadedObjectFlag_00f9bd90) {}
    virtual ~hkReferencedObject_00f9bd90() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f9bd90* b = static_cast<hkReferencedObject_00f9bd90*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f9bd90* b = static_cast<hkReferencedObject_00f9bd90*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f9bd90> struct hkArray_00f9bd90 { T_00f9bd90* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f9bd90() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f9bd90(hkFinishLoadedObjectFlag_00f9bd90) {}
  ~hkArray_00f9bd90() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f9bd90), 24); }
  T_00f9bd90& operator[](int i) { return m_data[i]; } const T_00f9bd90& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f9bd90* begin() { return m_data; }
  void pushBack(const T_00f9bd90& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f9bd90)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct V4x_00f9bd90 { float q[4]; float& operator()(int i) { return q[i]; } } __attribute__((aligned(16))); extern "C" { float fn_010574e4(float); float fn_010574f4(float); } static inline float sq(float x) { float r; __asm__("fsqrts %0,%1" : "=f"(r) : "f"(x)); return r; } 
void f_00f9bd90(const u32* p, V4x_00f9bd90* o_) { V4x_00f9bd90& o = *o_; const int v = *p; const int pt = v & 0x3ffff; float R = (float)((v >> 18) & 0x3ff); const int ip = (int)sq((float)pt); const float fp = (float)ip; R = 1.0f - (R / 1023.0f) * (R / 1023.0f); float tp = fp; tp += fp; float th = 0.0f; const float ph = (fp / 511.0f) * 0.5f * 3.14159265f; if (tp != 0.0f) th = ((float)((int)pt - ip * ip) / tp) * 0.5f * 3.14159265f; float x, y, z; x = fn_010574e4(th) * fn_010574f4(ph); y = fn_010574f4(th) * fn_010574f4(ph); z = fn_010574e4(ph); const float m = sq(1.0f - R * R); float& a0 = o(0); float& a1 = o(1); float& a2 = o(2); float& a3 = o(3); a0 = x * m; a1 = y * m; a2 = z * m; a3 = R; if (*p & 0x10000000) a0 = -a0; if (*p & 0x20000000) a1 = -a1; if (*p & 0x40000000) a2 = -a2; if (*p & 0x80000000) a3 = -a3; }
// as ._Z10f_00f9bd90PKjP12V4x_00f9bd90 00f9bd90

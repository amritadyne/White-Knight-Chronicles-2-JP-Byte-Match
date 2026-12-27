// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fccf08 { char m_bool; hkBool_00fccf08() {} hkBool_00fccf08(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fccf08 { int m_finishing; };
struct hkThreadMemory_00fccf08 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fccf08* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fccf08 {  virtual ~hkBaseObject_00fccf08() {} virtual void __first_virtual(); };
struct hkReferencedObject_00fccf08 : hkBaseObject_00fccf08 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00fccf08() { m_referenceCount = 1; } 
    hkReferencedObject_00fccf08(hkFinishLoadedObjectFlag_00fccf08) {}
    virtual ~hkReferencedObject_00fccf08() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fccf08* b = static_cast<hkReferencedObject_00fccf08*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fccf08* b = static_cast<hkReferencedObject_00fccf08*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fccf08> struct hkArray_00fccf08 { T_00fccf08* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fccf08() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fccf08(hkFinishLoadedObjectFlag_00fccf08) {}
  ~hkArray_00fccf08() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fccf08), 24); }
  T_00fccf08& operator[](int i) { return m_data[i]; } const T_00fccf08& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fccf08* begin() { return m_data; }
  void pushBack(const T_00fccf08& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fccf08)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Tm_00fccf08 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void* al(int n); virtual void fr(void* p); int z[3]; char* m_16; int y; char* m_24; char* m_28; void dc(void* p, int n, int k) __asm__("fn_00c8f930"); char* gt(int n) { char* c = m_16; void* r = c; char* e = c + n; if ((u32)m_28 < (u32)e) return (char*)al(n); m_16 = e; return (char*)r; } void rl(void* p) { m_16 = (char*)p; if ((int)m_24 == (int)p) fr(m_24); } }; extern __thread Tm_00fccf08* tls_m __asm__("hkThreadMemory__s_threadMemoryInstance"); extern "C" void fn_010571c4(void*, int, int); template <class T_00fccf08> struct Hk_00fccf08 { T_00fccf08* d; int n; int cap; T_00fccf08& operator[](int i) const { return d[i]; } void rs(int k) { const int o = cap & 0x3fffffff; if (k > o) { const int c2 = 2 * o; fn_010571c4(this, k < c2 ? c2 : k, sizeof(T_00fccf08)); } } }; template <class T_00fccf08> struct Lb_00fccf08 { T_00fccf08* p; int n; Lb_00fccf08(int k) : n(k) { p = (T_00fccf08*)tls_m->gt((k * sizeof(T_00fccf08) + 16) & ~15); } T_00fccf08& operator[](int i) { return p[i]; } ~Lb_00fccf08() { tls_m->rl(p); } }; struct Sp_00fccf08 { Hk_00fccf08<int>* m_0; int m_4; int st(Hk_00fccf08<int>& a); };
int Sp_00fccf08::st(Hk_00fccf08<int>& a) { const int n = a.n; int b = 0; int m = a[0]; for (int i = 1; i < n; i++) { if (m < a[i]) { m = a[i]; b = i; } } if (b != 0) { Lb_00fccf08<int> s(n); for (int i = 0; i < n; i++) s[i] = i; s[0] = b; s[b] = 0; int t = a[b]; a[b] = a[0]; a[0] = t; for (int j = 0; j < m_4; j++) { int& r = (*m_0)[j]; r = s[r]; } } return b; }
// as ._ZN11Sp_00fccf082stER11Hk_00fccf08IiE 00fccf08

// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d82474 { char m_bool; hkBool_00d82474() {} hkBool_00d82474(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d82474 { int m_finishing; };
struct hkThreadMemory_00d82474 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d82474* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d82474 { hkBaseObject_00d82474() { }  hkBaseObject_00d82474(int) {} virtual ~hkBaseObject_00d82474() ; virtual void __first_virtual(); };
struct hkReferencedObject_00d82474 : hkBaseObject_00d82474 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00d82474() : m_referenceCount(1) {} 
    hkReferencedObject_00d82474(hkFinishLoadedObjectFlag_00d82474) {}
    virtual ~hkReferencedObject_00d82474() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d82474* b = static_cast<hkReferencedObject_00d82474*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d82474* b = static_cast<hkReferencedObject_00d82474*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d82474> struct hkArray_00d82474 { T_00d82474* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d82474() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d82474(hkFinishLoadedObjectFlag_00d82474) {}
  ~hkArray_00d82474() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d82474), 24); }
  T_00d82474& operator[](int i) { return m_data[i]; } const T_00d82474& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d82474* begin() { return m_data; }
  void pushBack(const T_00d82474& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d82474)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00d82474 { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } void setAll(float f) { union { V4 q; float r[4]; } t; t.r[0] = f; q = vec_splat(t.q, 0); } };
struct Sh_00d82474 : hkReferencedObject_00d82474 { u32 m_8; int m_12; virtual void s0(); }; struct Ct_00d82474 { virtual void c0(); }; struct SC_00d82474 : Sh_00d82474, Ct_00d82474 { u32 m_20; SC_00d82474(int t, int c) __asm__("._ZN18hkpShapeCollectionC2Eii");  virtual void s1(); virtual void s2(); virtual void s3(); virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual void s8(); virtual void s9(); virtual void s10(); virtual void s11(); virtual void s12(); virtual void s13(); virtual void s14(); };
struct Sb_00d82474 { u8 m_t, m_st; u16 m_2; const void* m_4; u16 m_8, m_10; const void* m_12; u32 m_16; Sb_00d82474(int t): m_t(t) { m_t = t; m_st = 1; m_8 = 0; m_2 = 0; m_10 = 1; m_12 = 0; m_4 = 0; m_16 = 0; } };
struct TS_00d82474 : Sb_00d82474 { u32 z[7]; hkV_00d82474 m_48; u32 y[2]; u8 m_72, m_73; u32 m_76; int m_80; TS_00d82474() : Sb_00d82474(0) { m_73 = 0; m_48.zero(); m_80 = 0; } };
struct EM_00d82474 : SC_00d82474 { TS_00d82474 m_32; hkV_00d82474 m_128, m_144, m_160; int m_176; int m_180; int m_184, m_188; int m_192, m_196; hkArray_00d82474<int> m_200; u8 m_212; int m_216; float m_220; EM_00d82474(float r, int n); virtual void e0(); };
EM_00d82474::EM_00d82474(float r, int n) : SC_00d82474(14, 1) { m_220 = r; m_176 = n; m_128.setAll(1.0f); m_144.setAll(-3.40282e+38f); m_212 = 6; m_216 = 0; m_180 = 0; m_184 = 0; m_192 = 0; m_196 = 0; m_160.zero(); }
// as ._ZN11EM_00d82474C1Efi 00d82474
// as ._ZN11EM_00d82474C2Efi 00d827d8

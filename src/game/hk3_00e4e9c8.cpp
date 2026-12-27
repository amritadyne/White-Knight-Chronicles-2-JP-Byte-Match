// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e4e9c8 { char m_bool; hkBool_00e4e9c8() {} hkBool_00e4e9c8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e4e9c8 { int m_finishing; };
struct hkThreadMemory_00e4e9c8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e4e9c8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e4e9c8 { hkBaseObject_00e4e9c8() { }  hkBaseObject_00e4e9c8(int) {} virtual ~hkBaseObject_00e4e9c8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e4e9c8 : hkBaseObject_00e4e9c8 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e4e9c8() : m_referenceCount(1) {} hkReferencedObject_00e4e9c8(const hkReferencedObject_00e4e9c8&) { m_referenceCount = 1; }
    hkReferencedObject_00e4e9c8(hkFinishLoadedObjectFlag_00e4e9c8) {}
    virtual ~hkReferencedObject_00e4e9c8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e4e9c8* b = static_cast<hkReferencedObject_00e4e9c8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e4e9c8* b = static_cast<hkReferencedObject_00e4e9c8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e4e9c8> struct hkArray_00e4e9c8 { T_00e4e9c8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e4e9c8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e4e9c8(hkFinishLoadedObjectFlag_00e4e9c8) {}
  ~hkArray_00e4e9c8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e4e9c8), 24); }
  T_00e4e9c8& operator[](int i) { return m_data[i]; } const T_00e4e9c8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e4e9c8* begin() { return m_data; }
  void pushBack(const T_00e4e9c8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e4e9c8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00e4e9c8 { V4 q; }; struct In_00e4e9c8 { hkV_00e4e9c8 m_0, m_16; }; struct Fa_00e4e9c8 { virtual ~Fa_00e4e9c8(); }; struct Fb_00e4e9c8 { virtual ~Fb_00e4e9c8(); }; struct F0_00e4e9c8 { virtual ~F0_00e4e9c8(); u32 z[3]; }; struct Fi_00e4e9c8 : F0_00e4e9c8, Fa_00e4e9c8, Fb_00e4e9c8 { }; struct Oc_00e4e9c8; struct So_00e4e9c8 { V4 z; float m_16; int m_20; u32 y[2]; int m_32; u32 x[7]; int m_64, m_68; u32 w[2]; So_00e4e9c8() : m_16(1.0f), m_32(-1), m_64(0), m_20(-1), m_68(0) {} }; struct Cb_00e4e9c8 { virtual ~Cb_00e4e9c8() {} virtual void b0(); }; struct Co_00e4e9c8 : Cb_00e4e9c8 { const In_00e4e9c8* m_4; const Fb_00e4e9c8* m_8; const Fa_00e4e9c8* m_12; So_00e4e9c8* m_16; Oc_00e4e9c8* m_20; Co_00e4e9c8(const In_00e4e9c8* i, const Fi_00e4e9c8* f, So_00e4e9c8* s, Oc_00e4e9c8* o) { m_20 = o; m_4 = i; m_8 = f; m_12 = f; m_16 = s; } virtual void b1(); }; hkBool_00e4e9c8 fn_1(void* t, const hkV_00e4e9c8* a, const hkV_00e4e9c8* b, Co_00e4e9c8* c) __asm__("fn_01056e24"); struct Kr_00e4e9c8 { void* m_0; u32 z[4]; void* m_20; void cr(const In_00e4e9c8& i, const Fi_00e4e9c8* f, Oc_00e4e9c8& o); }; void Kr_00e4e9c8::cr(const In_00e4e9c8& i, const Fi_00e4e9c8* f, Oc_00e4e9c8& o) { Co_00e4e9c8 c(&i, f, 0, &o); So_00e4e9c8 s; c.m_16 = &s; fn_1(m_20, &i.m_0, &i.m_16, &c); }
// as ._ZN11Kr_00e4e9c82crERK11In_00e4e9c8PK11Fi_00e4e9c8R11Oc_00e4e9c8 00e4e9c8

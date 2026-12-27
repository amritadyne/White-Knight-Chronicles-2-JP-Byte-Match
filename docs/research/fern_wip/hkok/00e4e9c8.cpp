// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject* b = static_cast<hkReferencedObject*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T> struct hkArray { T* m_data; int m_size; int m_capacityAndFlags;
  hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray(hkFinishLoadedObjectFlag) {}
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV { V4 q; }; struct In { hkV m_0, m_16; }; struct Fa { virtual ~Fa(); }; struct Fb { virtual ~Fb(); }; struct F0 { virtual ~F0(); u32 z[3]; }; struct Fi : F0, Fa, Fb { }; struct Oc; struct So { V4 z; float m_16; int m_20; u32 y[2]; int m_32; u32 x[7]; int m_64, m_68; u32 w[2]; So() : m_16(1.0f), m_32(-1), m_64(0), m_20(-1), m_68(0) {} }; struct Cb { virtual ~Cb() {} virtual void b0(); }; struct Co : Cb { const In* m_4; const Fb* m_8; const Fa* m_12; So* m_16; Oc* m_20; Co(const In* i, const Fi* f, So* s, Oc* o) { m_20 = o; m_4 = i; m_8 = f; m_12 = f; m_16 = s; } virtual void b1(); }; hkBool fn_1(void* t, const hkV* a, const hkV* b, Co* c) __asm__("fn_01056e24"); struct Kr { void* m_0; u32 z[4]; void* m_20; void cr(const In& i, const Fi* f, Oc& o); }; void Kr::cr(const In& i, const Fi* f, Oc& o) { Co c(&i, f, 0, &o); So s; c.m_16 = &s; fn_1(m_20, &i.m_0, &i.m_16, &c); }
// as ._ZN2Kr2crERK2InPK2FiR2Oc 00e4e9c8

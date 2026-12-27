// flags: -O3 -fno-strict-aliasing -fno-exceptions
// Statement order and structure after fnv_decomp (https://github.com/momusdigital/fnv_decomp, CC0), a decompilation that contains Havok.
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
struct hkBaseObject { virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; }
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
struct Vec4 { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } const float& operator()(int i) const { return ((const float*)&q)[i]; } };
struct Mst { Vec4 z[11]; void init(const Vec4& p, const Vec4& r) __asm__("fn_01056c24"); };
struct MO : hkReferencedObject { hkBool m_8; u8 m_9; u16 m_10[2]; union { struct { Vec4 al_[0]; char z16[164]; float m_180; float m_184; }; }; Vec4 m_192, m_208, m_224, m_240[2]; u32 m_272[2]; u16 z280[3]; s16 m_286; MO(const Vec4& p, const Vec4& r, bool w); virtual void k(); };
static inline s16 hf(float f) { union { float f; s16 h[2]; } g; g.f = f; return g.h[0]; }
MO::MO(const Vec4& p, const Vec4& r, bool w) { Vec4 zz; zz.zero(); m_208.q = zz.q; m_224.q = zz.q; ((Mst*)((char*)this + 16))->init(p, r); m_180 = 0; m_184 = 0; m_8 = 0; if (w) m_9 = 15 & (int)p(0); else m_9 = 0xff; m_10[0] = 0; m_10[1] = 0; m_240[0] = zz; m_240[1] = zz; m_272[0] = 0; m_272[1] = 0; m_286 = hf(1.0f); }
// as ._ZN2MOC1ERK4Vec4S2_b 00dfd134
// as ._ZN2MOC2ERK4Vec4S2_b 00dfd234

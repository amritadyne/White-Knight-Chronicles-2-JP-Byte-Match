// Statement order and structure after fnv_decomp (https://github.com/momusdigital/fnv_decomp, CC0), a decompilation that contains Havok.
// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d825b8 { char m_bool; hkBool_00d825b8() {} hkBool_00d825b8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d825b8 { int m_finishing; };
struct hkThreadMemory_00d825b8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d825b8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d825b8 { hkBaseObject_00d825b8() {} virtual ~hkBaseObject_00d825b8() ; virtual void __first_virtual(); };
struct hkReferencedObject_00d825b8 : hkBaseObject_00d825b8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d825b8() { m_referenceCount = 1; } hkReferencedObject_00d825b8(const hkReferencedObject_00d825b8&) { m_referenceCount = 1; }
    hkReferencedObject_00d825b8(hkFinishLoadedObjectFlag_00d825b8) {}
    virtual ~hkReferencedObject_00d825b8() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d825b8* b = static_cast<hkReferencedObject_00d825b8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d825b8* b = static_cast<hkReferencedObject_00d825b8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d825b8> struct hkArray_00d825b8 { T_00d825b8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d825b8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d825b8(hkFinishLoadedObjectFlag_00d825b8) {}
  ~hkArray_00d825b8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d825b8), 24); }
  T_00d825b8& operator[](int i) { return m_data[i]; } const T_00d825b8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d825b8* begin() { return m_data; }
  void pushBack(const T_00d825b8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d825b8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct V3_00d825b8 { V4 q; }; struct Sh_00d825b8 { u32 z[3]; int m_12; u32 y[4]; __attribute__((aligned(16))) float v[3][4]; const float* vp() const { return (const float*)v; } } __attribute__((aligned(16))); struct T0_00d825b8 { u32 z[5]; int m_20; u32 y[18]; }; struct S0_00d825b8 { u32 z[6]; int m_24; u32 y[9]; }; extern "C" hkBool_00d825b8 fn_00d9fc18(const float* a, const float* b, const float* c, float t); extern float g_01433c8c; struct Em_00d825b8 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void a10(); virtual void a11(); virtual void a12(); virtual void a13(); virtual void a14(); virtual void a15(); virtual void a16(); virtual void a17(); virtual const Sh_00d825b8* gc(u32 k, char* b) const; u32 z[43]; int m_176; T0_00d825b8* m_180; int m_184; u32 y; S0_00d825b8* m_192; int m_196; u32 gn(u32 k) const; };
u32 Em_00d825b8::gn(u32 k) const { __attribute__((aligned(16))) char bf[256]; u32 sp = (k & 0x7fffffff) >> (32 - m_176); int ti = k & (~0U >> m_176); u32 ty = k & 0x80000000; while (1) { if (ty == 0) { if (++ti >= m_180[sp].m_20) { sp++; ti = 0; if (sp >= (u32)m_184) { if (m_196 == 0) return 0xffffffff; sp = 0; ty = 0x80000000; ti = -1; continue; } } } else { if (++ti >= m_192[sp].m_24) { sp++; if (sp >= (u32)m_196) return 0xffffffff; ti = 0; } } const u32 key = ty | ((sp << (32 - m_176)) | ti); const Sh_00d825b8* s = gc(key, bf); if (s->m_12 != 3) return key; if (!fn_00d9fc18(s->vp(), s->vp() + 4, s->vp() + 8, g_01433c8c)) return key; } }
// as ._ZNK11Em_00d825b82gnEj 00d825b8

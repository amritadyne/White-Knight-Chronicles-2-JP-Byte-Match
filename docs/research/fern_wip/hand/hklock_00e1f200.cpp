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
struct hkBool_00e1f200 { char m_bool; hkBool_00e1f200() {} hkBool_00e1f200(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e1f200 { int m_finishing; };
struct hkThreadMemory_00e1f200 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e1f200* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e1f200 {  virtual ~hkBaseObject_00e1f200() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e1f200 : hkBaseObject_00e1f200 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e1f200() { m_referenceCount = 1; } 
    hkReferencedObject_00e1f200(hkFinishLoadedObjectFlag_00e1f200) {}
    virtual ~hkReferencedObject_00e1f200() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e1f200* b = static_cast<hkReferencedObject_00e1f200*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e1f200* b = static_cast<hkReferencedObject_00e1f200*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e1f200> struct hkArray_00e1f200 { T_00e1f200* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e1f200() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e1f200(hkFinishLoadedObjectFlag_00e1f200) {}
  ~hkArray_00e1f200() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e1f200), 24); }
  T_00e1f200& operator[](int i) { return m_data[i]; } const T_00e1f200& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e1f200* begin() { return m_data; }
  void pushBack(const T_00e1f200& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e1f200)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00e1f200 { V4 q; void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } }; struct Rp_00e1f200 { hkReferencedObject_00e1f200* p; Rp_00e1f200() : p(0) {} void operator=(hkReferencedObject_00e1f200* q) { if (p) p->removeReference(); p = q; } }; struct Wc_00e1f200 : hkReferencedObject_00e1f200 { hkV_00e1f200 m_16; int m_32; float m_36; u8 m_40, a1; hkV_00e1f200 m_48, m_64; u8 m_80, m_81; float m_84; Rp_00e1f200 m_88, m_92; float m_96; int m_100; float m_104; Rp_00e1f200 m_108; int m_112; s8 m_116; u8 m_117; float m_120, m_124; int m_128, m_132; u8 m_136; float m_140, m_144; u8 m_148, m_149; float m_152; int m_156; u8 m_160, m_161, m_162; u8 m_163; float m_164, m_168; int m_172; u8 m_176; int m_180; float m_184, m_188, m_192, m_196; u8 m_200; s8 m_201; u8 m_202; u32 m_204; u8 m_208; float m_212; Wc_00e1f200(); virtual void b0(); void setv() { m_16.set(0, -9.8f, 0, 0); m_202 = 1; m_32 = 1024; m_48.set(-500.0f, -500.0f, -500.0f, 0); m_64.set(500.0f, 500.0f, 500.0f, 0); } };
Wc_00e1f200::Wc_00e1f200() { setv(); m_88 = 0; m_92 = 0; m_120 = 0.6f; m_112 = 0; m_100 = 250; m_124 = 1.0f; m_132 = 1; m_36 = 1.0f; m_128 = 4; m_136 = 0; m_140 = 0.524f; m_144 = 0.698f; m_148 = 0; m_84 = 0.1f; m_40 = 0; m_80 = 0; m_81 = 1; m_168 = 0.2f; m_176 = 1; m_180 = 1; m_184 = 3.0f; m_172 = 4; m_188 = 3.0f; m_192 = 4.0f; m_196 = 20.0f; m_164 = 0.02f; m_96 = 200.0f; m_104 = 1.0f / 30.0f; m_152 = 0.01f; m_149 = 0; m_156 = 20; m_200 = 1; m_163 = 1; m_204 = 64; m_160 = 0; m_161 = 0; m_162 = 0; m_116 = 2; m_117 = 0; m_201 = 2; m_212 = 0.0001f; m_108 = 0; m_208 = 1; }
// as ._ZN11Wc_00e1f200C1Ev 00e1f200

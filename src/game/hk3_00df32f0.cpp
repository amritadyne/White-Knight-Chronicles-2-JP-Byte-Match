// Order of the hkpEntity members after momusdigital/fnv_decomp (public repository).
#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() {} virtual void __first_virtual(); };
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
struct Sh; struct Wb : hkReferencedObject { u32 w[2]; const Sh* m_16; u32 a; void* m_24; u32 b; s8 m_32; u8 z[103]; Wb(const Sh* s, int t) __asm__("._ZN11WO_00e1feacC2EPK27hkReferencedObject_00e1feaci"); virtual ~Wb(); virtual void w0(); };
struct Ar { void* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} }; struct Ar2 { u32 d; int n; int c; Ar2() : d(0), n(0), c(0x80000000) {} };
struct Sm { void* d; u16 n; u16 c; Sm() : d(0), n(0), c(0x8000) {} }; struct Sm2 { u32 d; u16 n; u16 c; Sm2() : d(0), n(0), c(0x8000) {} }; struct Sm3 { int d; u16 n; u16 c; Sm3() : d(0), n(0), c(0x8000) {} };
struct Mt { u8 m_0; float m_4, m_8; Mt() : m_4(0.5f), m_8(0.4f) {} };
struct Sp { u32 m_0; u16 m_4; u8 m_6, m_7; Sp() : m_0(0), m_4(0), m_6(3), m_7(1) {} };
struct M0 { u32 zz; u32 z[68]; void* m_280; u32 q; M0() : m_280(0) { } virtual ~M0(); virtual void m0(); }; struct Mk : M0 {  Mk() { } virtual ~Mk(); virtual void m0(); }; 
struct En : Wb { Mt m_136; void* m_148; float m_152; u32 m_156; void* m_160; u16 m_164; Sm m_168; Ar m_176; Ar2 m_188; void* m_200; u8 m_204; u8 m_205; int m_208; Sp m_212; void* m_220; Mk m_224; Sm2 m_512; Sm3 m_520; void* m_528; En(const Sh* s); virtual ~En(); virtual void w0(); };
En::En(const Sh* s) : Wb(s, 1) { m_528 = (__typeof__(m_528))(u32)s; m_200 = (__typeof__(m_200))(u32)s; m_152 = 1.0f; m_164 = 0xffff; m_152 = 1.0f; m_208 = -1; m_205 = 0; m_528 = 0; m_156 = 0; m_200 = 0; m_220 = 0; m_148 = 0; m_160 = 0; m_528 = 0; }
// as ._ZN2EnC1EPK2Sh 00df32f0
// as ._ZN2EnC2EPK2Sh 00df3848

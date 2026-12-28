#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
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
  void pushBack(const T& t) { if (m_size == (0x3fffffff & m_capacityAndFlags)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Wo; struct A2 { u32* d; int n; int c; A2() { d = 0; n = 0; c = 0x80000000; } A2(int k) { d = 0; n = 0; c = 0x80000000; rr(k, 4); } void rr(int n, int s) __asm__("fn_00c86700"); void rs(int k) { const int o = c & 0x3fffffff; if (o < k) { int c2 = 2; c2 *= o; rr(k < c2 ? c2 : k, 4); } } }; struct T4 { u32 a, b, c, d; void z() { a = 0; b = 0; d = c = 0; } }; struct AS { u32 a; u16 b; AS() { a = -47; b = 0; } }; struct HB { u16 a, b, c; A2 m_8; HB() : m_8(4) { a = 0; c = b = 512; } }; struct CO : hkReferencedObject { T4 m_8; Wo* m_24; u32 m_28; CO(Wo* w) { m_24 = w; } }; static inline void cl(void* v) { u32* p = (u32*)v; p[1] = p[0] = 0; } struct U8 { u64 q; } __attribute__((packed, aligned(4))); struct P2 { u32 a, b; P2() { a = b = 0; } }; struct A3 { u32* d; int n; int c; A3() { d = 0; n = 0; c = 0x80000000; } }; struct W3214_m_40_0 : AS { W3214_m_40_0() {} }; struct W3214_m_40_1 : W3214_m_40_0 { W3214_m_40_1() {} }; struct W3214_m_40_2 : W3214_m_40_1 { W3214_m_40_2() {} }; struct SI : CO { u16 m_32; u16 m_34; u32 hi : 8, b22 : 2, b20 : 2, b18 : 2, b16 : 2, b14 : 2, b12 : 2, b10 : 2, lo : 10; W3214_m_40_2 m_40; struct W3244_m_56_0 : A3 { W3244_m_56_0() {} }; struct W3244_m_56_1 : W3244_m_56_0 { W3244_m_56_1() {} }; struct Q { u32 a, b; W3244_m_56_1 m_56; Q() { b = 0; a = 0; } } m_48; float m_68; A2 m_72; HB m_84; SI(Wo* w); };
SI::SI(Wo* w) : CO(w), m_34(0xffff), b22(0), b18(0), b14(1), b12(1), b10(0), m_68(-10.0f) { b16 = 0; m_8.z(); b20 = m_28 = 0; m_72.rs(4); }
// as ._ZN2SIC1EP2Wo 00e70b50
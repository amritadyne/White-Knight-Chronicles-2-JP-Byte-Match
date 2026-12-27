#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() { m_referenceCount = 0; }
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
struct Wo; struct En { u32 z[2]; Wo* m_8; u32 y[49]; u32 m_208; u8 x[20]; u8 m_232; }; struct Is : hkReferencedObject { u32 z[5]; int m_28; short m_32; short m_34; u8 m_36; u32 a : 2; u32 b : 2; u32 c : 2; u32 d : 2; u32 e : 2; u32 f : 2; u32 y[9]; int m_76; u32 y2[6]; Is(Wo* w) __asm__("fn_00e70b50"); void ad(En* e) __asm__("fn_00e70494"); void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* p = (hkReferencedObject*)TM->allocateChunk(n, 50); p->m_memSizeAndFlags = n; return p; } void operator delete(void* p) {} }; static inline int mxi(int a, int b) { return a > b ? a : b; } static inline int mx0(int a) { return a & ~(a >> 31); } struct Wo : hkReferencedObject { u32 z[6]; Is* m_32; int y; hkArray<Is*> m_40; hkArray<Is*> m_52; u32 x[28]; int m_176; u32 w[4]; hkBool m_196; void ae(En* e, int k); };
void Wo::ae(En* e, int k) { e->m_8 = this; if (e->m_232 == 5) { m_32->ad(e); return; } Is* s; __typeof__(m_40)& b40 = m_40; s = b40[0]; if (m_196) { const bool act = k == 1; hkArray<Is*>* a = &m_52; if (act) { a = &m_40; int i = a->m_size; while (--i >= (mx0(a->m_size - 20))) { Is* t = a->m_data[i]; if (t && t->f != 0) { if (mxi(t->m_76, t->m_28) + 4 < m_176) { t->b = 1; t->ad(e); return; } } } } s = new Is(this); s->f = act; s->e = act; s->m_36 = s->m_32 = a->m_size; if (a->m_size == (a->m_capacityAndFlags & 0x3fffffff)) fn_00c86620(a, 4); a->m_data[a->m_size++] = s; } s->ad(e); s->m_36 = e->m_208; }
// as ._ZN2Wo2aeEP2Eni 00e41650
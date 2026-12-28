#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() ;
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
struct Cd { u32 m_0; u32 m_4; u32 m_8; const Cd* m_12; }; template <class T> struct Pd { T m; operator T() const { return m; } T operator->() const { return m; } void operator=(const T& t) { m = t; } } __attribute__((aligned(16))); struct Cp { V4 a; V4 b; }; struct Pt { Cp c; u32 m_32, m_36, m_40, m_44; }; struct Ev { Cp c; const Cd* m_32; const Cd* m_36; }; struct Co { u32 z; float m_4; Pd<Pt*> m_16, m_32; Pd<int> m_48; Pd<int> m_64; }; static inline float ds(const Cp& c) { return ((const float*)&c)[7]; } static inline u32 rt(const Cd* p) { while (p->m_12) p = p->m_12; return (u32)p; } void f(const Ev& e, Co& t) { if (t.m_48 == 0) return; Pt* p; if (t.m_64 < t.m_48) { p = t.m_32; t.m_64 = t.m_64 + 1; t.m_32 = t.m_32 + 1; } else { p = &t.m_16.m[0]; for (int i = 1; i < t.m_64; i++) { Pt* q = &t.m_16.m[i]; if (ds(q->c) > ds(p->c)) p = q; } const float d = ds(p->c); if (!(ds(e.c) < d)) return; } __typeof__(e.c)& b331 = e.c; p->c = b331; p->m_32 = rt(e.m_32); p->m_40 = rt(e.m_36); p->m_36 = e.m_32->m_4; p->m_44 = e.m_36->m_4; if (t.m_4 > ds(e.c)) t.m_4 = ds(e.c); }
// as ._Z1fRK2EvR2Co 00fe5430
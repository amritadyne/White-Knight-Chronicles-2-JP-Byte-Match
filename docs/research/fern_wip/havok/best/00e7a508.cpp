#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} 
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
struct Co { virtual ~Co(); virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void ac(int t, const char* n, const void* p, int u, int a); void ob(const char* n, const void* p, int u, int a) __asm__("._ZN11SC_00cd9fa01aEPKcPKvii"); }; struct En { u8 m_0, m_1, m_2, m_3; }; struct In; typedef void (*Fs)(En*, void*, const In&, Co&); struct Di { char z[5824]; struct R { u32 y[3]; Fs m_12; u32 w[12]; } m_t[1]; }; struct In { const Di* d; }; struct Se { int m_0; u32 z[3]; }; extern "C" int fn_00cd9adc(int); struct TK { Se** m_0; int m_4; int m_8; void st(const In& in, Co& c) const; }; void TK::st(const In& in, Co& c) const { if (m_8 >= 0) { const int a = fn_00cd9adc(m_8 * 4); c.ac(3, "SectorPtrs", m_0, m_4 * 4, a); } for (int i = 0; ; i++) { const Se* s = m_0[i]; char* cur = (char*)s + 16; const int n = s->m_0 + 16; char* end = (char*)s + n; c.ob("Sector", s, s->m_0 + 16, 512); do { En* e = (En*)cur; switch (e->m_0) { case 1: return; case 0: cur += e->m_3; break; { int n; case 4: case 5: case 12: case 13: n = 32; goto L; case 2: case 3: case 6: case 10: case 11: case 14: n = 16; L: { const Di::R& r = in.d->m_t[e->m_1]; if (r.m_12) r.m_12(e, (void*)(n + (u32)cur), in, c); cur += e->m_3; } break; } default: break; } } while (cur < end); } }
// as ._ZN2TK2stERK2InR2Co 00e7a508
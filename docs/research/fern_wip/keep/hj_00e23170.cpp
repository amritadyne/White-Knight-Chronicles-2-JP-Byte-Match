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
struct In; struct Ou; struct Aq { virtual ~Aq(); virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void pr(void* a, void* b, In& i, Ou& o); }; struct Ag { u32 z[2]; Aq* m_8; signed char m_12; void* m_16; void* m_20; }; struct Qi { u32 a[4]; } ; struct Q2 { u64 a, b; }; struct Qu { Q2 a; u64 b[8]; }; struct Di { u8 z[6960]; Qu m_u[8]; }; struct In { Di* m_0; u32 z[19]; Q2 m_80; u32 y[28]; void* m_208; }; struct Ou { void* m_0; u32 z[7]; u8 m_32[3104]; float m_3136; u32 y[23]; u32 m_3232; }; extern "C" void fn_00e842a8(Ag& a, In& i, Ou& o, Aq* q); struct Gl { u32 m_4; virtual ~Gl(); virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void v19(); virtual void v20(); virtual void v21(); virtual void v22(); virtual void v23(); virtual hkBool ok(); }; extern Gl* g_01557290; static inline void in(Ag& a, In& i, Ou& o) { o.m_0 = o.m_32; o.m_3136 = 3.40282e+38f; o.m_3232 = 0; i.m_208 = &i.m_0->m_u[0].b[6]; i.m_80 = i.m_0->m_u[a.m_12].a; fn_00e842a8(a, i, o, a.m_8); if (!g_01557290->ok().m_bool) g_01557290->m_4 = 1; if (g_01557290->m_4 != 1 && o.m_0 != o.m_32) a.m_8->pr(a.m_16, a.m_20, i, o);  } static inline void i2(Ag& a, In& i, Ou& o) { in(a, i, o); } static inline void ok() {  } static inline void p1(Ag& a, In& i, Ou& o) { o.m_0 = o.m_32; o.m_3136 = 3.40282e+38f; o.m_3232 = 0; i.m_208 = &i.m_0->m_u[0].b[6]; i.m_80 = i.m_0->m_u[a.m_12].a; fn_00e842a8(a, i, o, a.m_8); if (!g_01557290->ok().m_bool) g_01557290->m_4 = 1;  } static inline void p2(Ag& a, In& i, Ou& o) { if (g_01557290->m_4 != 1 && o.m_0 != o.m_32) a.m_8->pr(a.m_16, a.m_20, i, o);  } struct Si { __attribute__((always_inline)) void fw_pag(Ag& a, u32 i_, Ou& o); };
inline void Si::fw_pag(Ag& a, u32 i_, Ou& o)  { In& i = *(In*)i_; p1(a, i, o); ok(); p2(a, i, o); }
void f(Si* self, Ag& a, u32 i_, u32 o) { (self)->fw_pag(a, i_, *(Ou*)o); }
// as ._Z1fP2SiR2Agjj 00e23170

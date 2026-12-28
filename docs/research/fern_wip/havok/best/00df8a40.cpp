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
struct Wo; struct WO { u32 z[2]; Wo* m_8; u32 y; void* m_16; }; struct En; struct Sm { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void rc(WO** e, int n, Wo* w, int m); }; struct Bd { u32 z[6]; u8 m_24; }; struct Op { u8 t; WO* e; Op(WO* x) : e(x) { t = 22; } }; extern "C" { void fn_00e05dc8(Wo*, const Op&); void fn_00e05df0(Wo*); void fn_00e05e24(Wo*); void fn_00e23cf8(WO** e, int n, Wo* w); hkBool fn_00df2b80(const WO*); void fn_00df2d68(WO*); void fn_00e381d0(Wo*, En&); } struct Wo { u32 z[2]; Sm* m_8; u32 y[19]; Bd* m_88; u32 x[11]; int m_136; int m_140; int m_144; int m_148; u8 m_152; u32 w[1]; int m_160; u32 v[11]; u8 m_208, m_209, m_210; void ul() { if (--m_144 == 0 && !m_152) { if (m_136) fn_00e05e24(this); if (m_160 == 1 && m_140) fn_00e05df0(this); } } }; struct Mo { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void a10(); virtual void a11(); virtual void a12(); virtual void a13(); virtual void a14(); virtual void a15(); virtual void st(); u32 z; u8 m_8; }; struct En : WO { u32 x[51]; u32 m_224[8]; Mo& mo() const { return *(Mo*)m_224; } __attribute__((always_inline)) void fw_st(); void um(); void rb(Wo* w); };static inline void rbt(Wo* w, En& x) { fn_00e381d0(w, x); } inline void En::rb(Wo* w) { fn_00e381d0(w, *this); } static inline void ur(WO& e, En* x) { Wo* w = e.m_8; if (w) { if (w->m_144 == 0) { w->m_144++; WO* q = x; w->m_8->rc(&q, 1, w, 7); if (e.m_16) fn_00e23cf8(&q, 1, w); if (!fn_00df2b80(&e)) { if (w->m_210 && x->mo().m_8 != 5) fn_00df2d68(&e); x->rb(w); } if (w->m_88) w->m_88->m_24 = 1; w->ul(); } else { fn_00e05dc8(w, Op(x)); } } }
inline void En::fw_st()  { mo().st(); ur(*this, this); }
void f(u32 self) { ((En*)self)->fw_st(); }
// as ._Z1fj 00df8a40

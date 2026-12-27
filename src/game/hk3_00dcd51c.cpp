// hkpBvAgent::getClosestPoints. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
#include "wkc2_hktimer.h"
extern __thread hk_mon_stream* hkMonitorStream__m_instance;
extern const char S1[], S2[], S3[], S4[];
#define BEGIN() HK_TIMER_LIST(*hkMonitorStream__m_instance, S1, S2)
#define SPLIT() HK_TIMER(*hkMonitorStream__m_instance, S3, 12)
#define END() HK_TIMER(*hkMonitorStream__m_instance, S4, 12)
struct hkpShape { void* vt; int z[2]; int type; };
struct hkpBvShape : hkpShape { const hkpShape* bounding; void* cvt; const hkpShape* child; };
struct hkpCdBody { const hkpShape* shape; u32 key; const void* motion; const hkpCdBody* parent;
  hkpCdBody(const hkpCdBody* p) { parent = p; motion = p->motion; }
  void setShape(const hkpShape* s, u32 k) { shape = s; key = k; } };
struct hkBool { char v; hkBool() {} hkBool(bool b) { v = b; } operator bool() const { return v != 0; } };
struct hkpCdBodyPairCollector { virtual ~hkpCdBodyPairCollector() {} virtual void addCdBodyPair(const hkpCdBody&, const hkpCdBody&); };
struct hkpFlagCdBodyPairCollector : hkpCdBodyPairCollector { bool hit; hkpFlagCdBodyPairCollector() { reset(); } void reset() { hit = false; } virtual ~hkpFlagCdBodyPairCollector() {} virtual void addCdBodyPair(const hkpCdBody&, const hkpCdBody&); };
struct Vec { float x, y, z, w; } __attribute__((aligned(16)));
union UF { vector float q; float f[4]; }; struct Q4 { float x, y, z, w; }; struct V4 { vector float q; void sw(float f) { ((UF*)this)->f[3] = f; } }; struct CP { V4 pos, normal; void sd(float d) { normal.sw(d); } }; struct hkpCdPointCollector { float earlyOut; virtual ~hkpCdPointCollector() {} virtual void addCdPoint(const void*); void reset() { earlyOut = 3.40282e+38f; } };
struct ClosestCollector : hkpCdPointCollector { hkBool hit; CP cp; ClosestCollector() { reset(); }  virtual void addCdPoint(const void*); void reset() { hit = false; cp.sd(3.40282e+38f); earlyOut = 3.40282e+38f; } };
struct hkpCollisionInput; struct LInput; struct Mgr; struct hkResult { int z[4]; void* owner; };
struct hkpCollisionAgent { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3();
  virtual void getPenetrations(const hkpCdBody&, const hkpCdBody&, const hkpCollisionInput&, hkpCdBodyPairCollector&);
  virtual void getClosestPoints(const hkpCdBody&, const hkpCdBody&, const hkpCollisionInput&, hkpCdPointCollector&);
  virtual void linearCast(const hkpCdBody&, const hkpCdBody&, const LInput&, hkpCdPointCollector&, hkpCdPointCollector*);
  virtual void processCollision(const hkpCdBody&, const hkpCdBody&, const hkpCollisionInput&, hkResult&);
  virtual void cleanup(void*); int ref; Mgr* mgr; };
typedef hkpCollisionAgent* (*Create)(const hkpCdBody&, const hkpCdBody&, const hkpCollisionInput&, Mgr*);
struct Entry { Create create; int z[4]; };
struct hkpCollisionDispatcher { char z[416]; u8 types[32][32]; u8 predTypes[32][32]; Entry entries[256];
  hkpCollisionAgent* make(const hkpCdBody& a, const hkpCdBody& b, const hkpCollisionInput& in, Mgr* m); };
struct hkpCollisionInput { hkpCollisionDispatcher* d; int z[19]; int pred; };
inline hkpCollisionAgent* hkpCollisionDispatcher::make(const hkpCdBody& a, const hkpCdBody& b, const hkpCollisionInput& in, Mgr* m) {
  int ta = a.shape->type; int tb = b.shape->type; int k;
  if (in.pred) k = predTypes[ta][tb]; else k = types[ta][tb];
  return entries[k].create(a, b, in, m); }
struct hkpBvAgent : hkpCollisionAgent { hkpCollisionAgent* bv; hkpCollisionAgent* child; };
struct LInput : hkpCollisionInput { u32 w[16]; }; struct PInput : hkpCollisionInput { u32 w[16]; }; 
static inline hkpCollisionAgent* getNewAgent(const hkpCdBody& a, const hkpCdBody& b, const hkpCollisionInput& in, Mgr* m) { return in.d->make(a, b, in, m); }
static inline hkpCollisionAgent* gn(const hkpCdBody& a, const hkpCdBody& b, const LInput& in, Mgr* m) { return in.d->make(a, b, in, m); }
extern "C" void fn_00dcd51c(hkpBvAgent* t, const hkpCdBody& a, const hkpCdBody& b, const LInput& in, hkpCdPointCollector& o, hkpCdPointCollector* st) {
  BEGIN();
    const hkpBvShape* s = static_cast<const hkpBvShape*>(a.shape);
    hkpCdBody n(&a); n.setShape(s->bounding, 0xffffffff); ClosestCollector c;
    t->bv->linearCast(n, b, in, c, &c);
    if (c.hit) {
      SPLIT();
      n.setShape(s->child, 0);
      if (!t->child) t->child = gn(n, b, in, t->mgr);
      t->child->linearCast(n, b, in, o, st);
    }
  END();
}

// 00df8a40 00df8c48 00df8e50 00df9058: 93.8% with -ffunction-sections: world and shape must load through the extended pointer copy.
#include "wkc2.h"
struct hkBoolS { char v; operator bool() const { return v != 0; } };
struct hkpEntity; struct hkpWorld; struct hkpMotion { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void aa(); virtual void ab(); virtual void ac(); virtual void ad(float); virtual void ae(float); virtual void af(float); virtual void ag(float); u16 size, count; char type; };
struct hkpWorldSimulation { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void reintegrate(hkpEntity** e, int n, hkpWorld* w, int what); };
struct Q { char z[24]; char flag; };
struct hkpWorldOperation { u8 type; hkpEntity* entity; int c; };
extern "C" { void fn_00e05e24(hkpWorld*); void fn_00e05df0(hkpWorld*); void fn_00e05dc8(hkpWorld*, const hkpWorldOperation&); void fn_00e23cf8(hkpEntity**, int, hkpWorld*); hkBoolS fn_00df2b80(const hkpEntity*); void fn_00e381d0(hkpWorld*, hkpEntity*); void fn_00df2d68(hkpEntity*); }
struct hkpWorld { int z[2]; hkpWorldSimulation* sim; int z1[19]; Q* q88; int z2[11]; int pending136; int pending140; int lock; int y; hkBoolS block; int yy; int st160; char zz[46]; hkBoolS b210; 
  void lockIt() { lock++; } void unlock() { if (--lock == 0 && !block) { if (pending136) fn_00e05e24(this); if (st160 == 1 && pending140) fn_00e05df0(this); } } };
struct hkpEntity { int z[2]; hkpWorld* world; int z1; const void* shape; char zz[204]; hkpMotion motion; hkpMotion* getMotion() { return &motion; } };
struct hkpRigidBody : hkpEntity {};
static inline void update(hkpEntity* e0) { hkpEntity* t = e0; hkpWorld* w = t->world; if (w) { if (w->lock) { hkpWorldOperation op; op.type = 22; op.entity = t; fn_00e05dc8(w, op); return; } w->lockIt(); hkpEntity* e[1]; e[0] = t; w->sim->reintegrate(e, 1, w, 7); if (t->shape) fn_00e23cf8(e, 1, w); if (!fn_00df2b80(t)) { if (w->b210 && t->motion.type != 5) fn_00df2d68(t); fn_00e381d0(w, t); } Q* q = w->q88; if (q) q->flag = 1; w->unlock(); }  }
extern "C" void fn_00df8a40(hkpRigidBody* r, float f) { r->getMotion()->ag(f); update(r); }
extern "C" void fn_00df8c48(hkpRigidBody* r, float f) { r->getMotion()->ad(f); update(r); }
extern "C" void fn_00df8e50(hkpRigidBody* r, float f) { r->getMotion()->af(f); update(r); }
extern "C" void fn_00df9058(hkpRigidBody* r, float f) { r->getMotion()->ae(f); update(r); }

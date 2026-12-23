// Constructor of a listener that registers itself with the world (C1 and C2).
#include "wkc2.h"
struct hkBaseObject { virtual ~hkBaseObject(); }; struct hkReferencedObject : hkBaseObject { virtual void p0(); virtual void p1(); virtual void p2(); virtual void p3(); virtual void p4(); virtual void p5(); u16 size, count; hkReferencedObject() : count(1) {} virtual ~hkReferencedObject(); };
struct L1 { virtual ~L1() {} virtual void x(); virtual void x1(); virtual void x2(); virtual void x3(); virtual void x4(); }; struct L2 { virtual ~L2() {} virtual void y(); }; struct hkpWorld;
extern "C" { void fn_00e06510(hkpWorld*, L1*); void fn_00e06464(hkpWorld*, L2*); }
struct unk_00e4e78c : hkReferencedObject, L1, L2 { hkpWorld* w; int i20; u8 b24, b25; unk_00e4e78c(hkpWorld* w, u8 f); virtual ~unk_00e4e78c(); virtual void x(); virtual void y(); };
unk_00e4e78c::unk_00e4e78c(hkpWorld* ww, u8 f) : w(ww), i20(0), b24(1), b25(f) { fn_00e06510(w, this); fn_00e06464(w, this); }

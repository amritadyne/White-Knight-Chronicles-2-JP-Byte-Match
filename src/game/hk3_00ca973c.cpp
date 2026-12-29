#include "wkc2_lock.h"
struct Cs_00ca973c : HkLock { Cs_00ca973c(); ~Cs_00ca973c(); static Cs_00ca973c s; };

inline Cs_00ca973c::Cs_00ca973c() { node.spin = 0; node.next = 0; node.prev = 0;LockAttr t; t.recursive = 32; t.shared = 0; t.protocol = 2;if (fn_0105afe8(mutex, &t) == 0) { owner = -1; fn_01057a68(this); self = this; } }
inline Cs_00ca973c::~Cs_00ca973c() { fn_0105b1c8(mutex); lock_unlink(&node, &s); }
Cs_00ca973c Cs_00ca973c::s;
// as ._Z41__static_initialization_and_destruction_0ii 00ca973c

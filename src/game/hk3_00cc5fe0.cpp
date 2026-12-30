#include "wkc2.h"
extern "C" void fn_00c86620(void* a, int s);
struct En { const char* n; u32 c; En(const char* a, u32 b) : n(a), c(b) {} };
template<class T> struct Ar { T* d; int n; int c; void pb(const T& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n++] = t; } };
struct Cc { u32 z[2]; Ar<En> a; void go() __asm__("xg"); };
void Cc::go() {
  a.pb(En("Physics", 0xff404040));
  a.pb(En("Narrowphase", 0xff6495ed));
  a.pb(En("Broadphase", 0xff0000ff));
  a.pb(En("3AxisSweep", 0xff191970));
  a.pb(En("WaitForExport", 0xff483d8b));
  a.pb(En("SplitIsle", 0xffa52a2a));
  a.pb(En("PostCollide", 0xfff5f5dc));
  a.pb(En("Maintenance", 0xffffff00));
  a.pb(En("InterIsland", 0xffffff00));
  a.pb(En("PendingOps", 0xffffff00));
  a.pb(En("ConstraintCallbacks", 0xffffff00));
  a.pb(En("SingleObj", 0xffd2b48c));
  a.pb(En("TOIs", 0xffffd700));
  a.pb(En("PostSimCB", 0xfff5deb3));
  a.pb(En("Integrate", 0xff008000));
  a.pb(En("Actions", 0xff00ff7f));
  a.pb(En("SetupJobs", 0xff32cd32));
  a.pb(En("BuildJacTask", 0xff2e8b57));
  a.pb(En("BuildAccumulators", 0xff808000));
  a.pb(En("BuildJacobians", 0xff228b22));
  a.pb(En("Solver", 0xff98fb98));
  a.pb(En("Solve", 0xff98fb98));
  a.pb(En("IntegrateMotions", 0xff90ee90));
  a.pb(En("SolverExport", 0xff8fbc8f));
  a.pb(En("GetNextJob", 0xff8b0000));
  a.pb(En("WaitForSignal", 0xff800000));
  a.pb(En("LockQueue", 0xffff0000));
  a.pb(En("CriticalLock", 0xffdc143c));
  a.pb(En("AnimationJobs", 0xff9370db));
  a.pb(En("Display Prepare", 0xff00008b));
  a.pb(En("Display Release", 0xff00008b));
  a.pb(En("Collide", 0xff006400));
  a.pb(En("hkSpuMoppRaycastQuery", 0xff9370db));
  a.pb(En("KdBuildSetupJob", 0xff00008b));
  a.pb(En("KdBuildFastDist", 0xff191970));
  a.pb(En("KdBuildFastDistSub", 0xff6495ed));
}
// as .xg 00cc5fe0

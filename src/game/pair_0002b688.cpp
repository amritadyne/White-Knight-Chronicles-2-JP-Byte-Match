#include "wkc2.h"
struct P3 { int x, y, z;  }; struct G { char p[4800]; P3 v; }; extern G g_0002b688_0;
extern "C" P3 fn_0002b688(P3 p) { P3 r = g_0002b688_0.v; g_0002b688_0.v = p; return r; }

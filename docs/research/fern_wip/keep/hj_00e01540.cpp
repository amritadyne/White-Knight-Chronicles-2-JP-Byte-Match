struct Fl { int f; };
template <class T> struct Ar { T* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} };
struct WO { virtual ~WO(); int z[33]; WO(Fl) __asm__("fn_00e1fdfc"); };
struct Ph : WO { Ar<int> a, b; Ph(Fl f) : WO(f) {} virtual ~Ph(); };
struct SP : Ph { int y[44]; SP(Fl f) : Ph(f) {} virtual ~SP(); };
struct Sm : SP { Ar<int> c; Sm(Fl f); virtual ~Sm(); };
Sm::Sm(Fl f) : SP(f) {}
// as ._ZN2SmC1E2Fl 00e01540

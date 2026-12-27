#include "wkc2.h"
extern "C" struct Fl { u32 a : 22, b : 1, c : 1, d : 3, e : 1, f : 1, g : 3; void go() { e = 0; b = 1; f = 0; c = 1; } }; struct S { char p[272]; Fl f; }; extern "C" void fn_0012fc1c(S* s) { s->f.go(); }

#include "wkc2.h"
#include "wkc2.h"
template<class T> inline const T& mx(const T& a, const T& b) { return a < b ? b : a; }
template<class T> inline const T& mn(const T& a, const T& b) { return b < a ? b : a; }
struct S { char z[112]; int w_, h_; int w() const { return w_; } int h() const { return h_; } };
extern "C" u32 fn_0018ac24(S* s, int x, int y) { int a; a = mx(mn(x, s->w()), 0); u32 b = mx(mn(y, s->h()), 0); return (1 + s->w()) * b + a;}

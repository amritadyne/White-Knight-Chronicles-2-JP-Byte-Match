#include "wkc2.h"
#include "wkc2.h"
extern "C" { void* fn_00bc8580(void*, const void*, unsigned long); void* fn_00bc80a0(void*, int, unsigned long); int fn_00b85270(int, int, u8*, u8*); }
int f(int w, int h, u8* s, u8* o) { u8 a[128 * 64]; u8 b[256 * 32]; fn_00bc80a0(a, 0, 8192); fn_00bc80a0(b, 0, 8192); int nx = 1 + (w - 1) / 128; int ny = 1 + (h - 1) / 64; int tw = 128, th = 64, bw = 256, bh = 32; if (nx == 1) { tw = w; bw = w * 2; } if (ny == 1) { th = h; bh = h / 2; } for (int y = 0; y < ny; y++) for (int x = 0; x < nx; x++) { const u8* q3 = &o[(tw * nx) * 64 * y + x * tw]; const u8* q2 = &s[y * bh * (bw * nx) + bw * x]; const u8* q1 = &s[(tw * nx) * 64 * y + x * tw]; for (int i = 0; i < th; i++) fn_00bc8580(a + i * 128, &q1[(tw * nx) * i], tw); for (int i = 0; i < bh; i++) fn_00bc8580(b + i * 256, &q2[i * (bw * nx)], bw); fn_00b85270(128, 64, b, a); for (int i = 0; i < th; i++) fn_00bc8580((u8*)(&q3[(tw * nx) * i]), a + i * 128, tw); } return 0; }
// as ._Z1fiiPhS_ 00b86724

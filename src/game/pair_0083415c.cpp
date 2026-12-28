#include "wkc2.h"
#include "wkc2_ppu.h"
struct E { char p[16]; vector float v; float x, y, t, w; }; 
extern "C" {
extern "C" void fn_0083415c(E* e) { for (int i = 0; i < 16; i++) { E* q = &e[i]; if (q->t > 0.0f) { q->t -= 0.1f; q->x += vec_extract(q->v, 0); q->y += vec_extract(q->v, 1); } } }
}

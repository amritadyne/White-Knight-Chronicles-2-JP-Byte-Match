/* The PPU intrinsics (__fsqrts, __lwsync, __lwbrx ...) and vector helpers.
 * Apart from wkc2.h: any declaration added there changes the code GCC makes
 * for a few functions in files that never use it. */
#ifndef WKC2_PPU_H
#define WKC2_PPU_H

#include <ppu_intrinsics.h>

/* A float in all four elements of a vector: a constant is read with lvlx from
 * the TOC, a variable goes through the stack (lvewx). */
static inline vector float vsplat(float x) { return (vector float){x, x, x, x}; }

#endif

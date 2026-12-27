#include "wkc2_dlmalloc.h"
extern "C" { int fn_00b9c668(mstate, mchunkptr); int fn_00b9c7a4(mstate, mchunkptr); int fn_00b9c854(mstate, mchunkptr); int fn_00b9ca30(mstate, tchunkptr); int fn_00b9cd24(mstate, mchunkptr); int fn_00b9c6bc(mstate, mchunkptr); msegmentptr fn_00b9c634(mstate, char*); }
#define A(x) if (!(x)) return 1
int f(mstate m, void* mem, size_t s) { if (mem != 0) { mchunkptr p = mem2chunk(mem); size_t sz = p->head & ~(PINUSE_BIT|CINUSE_BIT); if (fn_00b9c7a4(m, p)) return 1; A((sz & CHUNK_ALIGN_MASK) == 0); A(sz >= MIN_CHUNK_SIZE); A(sz >= s); A(sz < (s + MIN_CHUNK_SIZE)); } return 0; }
// as ._Z1fP12malloc_statePvj 00b9c994

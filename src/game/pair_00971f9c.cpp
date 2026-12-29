#include "wkc2.h"
struct P { char p[84]; u32 k84; }; struct E { u32 k0; };
extern "C" int fn_00971f9c(void*, P* p, E* e) { if (!p || !e) return 0; if (e->k0 & 2) p->k84 |= 8; if (e->k0 & 16) p->k84 |= 256; if (e->k0 & 32) p->k84 |= 2048; if (e->k0 & 128) p->k84 |= 4; if (e->k0 & 256) p->k84 |= 16; if (e->k0 & 512) p->k84 |= 64; if (e->k0 & 1024) p->k84 |= 128; if (e->k0 & 2048) p->k84 |= 512; if (e->k0 & 4096) p->k84 |= 1024; if (e->k0 & 65536) p->k84 |= 65536; if (e->k0 & 131072) p->k84 |= 131072; return 0; }

#include "wkc2.h"
static char pad_003c31cc[224]; extern "C" void* stub_pad_003c31cc() { return pad_003c31cc; } extern "C" { u32 fn_000769b4(const char*, const char*, int, int, int, int); u32 fn_00bc86f0(const char*, const char*, int, int, int, int); extern char g_003c31cc_9[]; } enum K { KA = 1, KB = 2, KC = 4, KD = 8, KE = 16, KF = 32 , KZ = 0 };
extern "C" {
extern "C" K fn_003c31cc(void* s, u32 k) { static u32 t[6] = {fn_000769b4(g_003c31cc_9, "k001", 0, -1, 0, 0), fn_000769b4(g_003c31cc_9, "k002", 0, -1, 0, 0), fn_000769b4(g_003c31cc_9, "k003", 0, -1, 0, 0), fn_000769b4(g_003c31cc_9, "k004", 0, -1, 0, 0), fn_000769b4(g_003c31cc_9, "k005", 0, -1, 0, 0), fn_000769b4(g_003c31cc_9, "k101", 0, -1, 0, 0)}; if (t[0] == k) return KA; if (t[1] == k) return KB; if (t[2] == k) return KC; if (t[3] == k) return KD; if (t[4] == k) return KE; if (t[5] == k) return KF; return (K)0; }
}

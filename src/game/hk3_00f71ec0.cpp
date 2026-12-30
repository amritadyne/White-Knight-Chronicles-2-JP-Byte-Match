// The structure follows hkaSkeletonMapperUtils::lockTranslationsAutomatically in the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
struct Osb { virtual ~Osb() __asm__("fn_01057404"); u32 a, b; };
struct Oss : Osb { Oss(char* p, int n) __asm__("fn_010573d4"); virtual ~Oss() {} Oss& operator<<(const char*) __asm__("fn_010573e4"); Oss& operator<<(u32) __asm__("fn_01057414"); Oss& operator<<(float) __asm__("fn_01057424"); };
struct Er { virtual ~Er(); virtual void v2(); virtual void v3(); virtual int ms(int t, int id, const char* b, const char* f, int l); virtual void v5(); virtual void v6(); virtual void v7(); virtual void sb(int id, const char* n); virtual void se(); };
extern Er* g_01558b94;
struct Bn { const char* nm; bool lk; }; struct Sk { const char* nm; u32 a[2]; Bn** b; int n; };
template<class T> struct Ar { T* d; int n; int c; };
enum HR { OK, FL };
struct Mp { s16 a, b; u32 y[15]; } ; struct Md { const Sk* a; const Sk* b; Ar<Mp> m; };
#define R(K, I, L, E) { char bf[512]; Oss o(bf, 512); o << E; g_01558b94->ms(K, I, bf, "Mapper/hkaSkeletonMapperUtils.cpp", L); }
extern "C" HR xg(Md* m);
HR xg(Md* m) { const Sk* A = m->a; const Sk* B = m->b; int a = A->n; int b = B->n;
  const Ar<Mp>& v = m->m; for (int i = 0; i < v.n; i++) { const Mp& p = v.d[i]; if (p.a < a) { if (p.b >= B->n) { R(1, 0xabba782a, 574, "Invalid mapping - cannot lock translation based on it") return FL; } a = p.a; b = p.b; break; } }
  if (a == A->n) { R(1, 0xabba782a, 583, "Invalid mapping - cannot lock translations based on it") return FL; }
  g_01558b94->sb(0x87e5654e, "lockTranslationsAutomatically");
  R(0, -1, 591, "Locking translations in skeleton " << A->nm << " from bone " << A->b[a]->nm)
  for (int i = 0; i < A->n; i++) A->b[i]->lk = i > a;
  R(0, -1, 600, "Locking translations in skeleton " << B->nm << " from bone " << B->b[b]->nm)
  for (int i = 0; i < B->n; i++) B->b[i]->lk = b < i;
  g_01558b94->se(); return OK; }
// as .xg 00f71ec0

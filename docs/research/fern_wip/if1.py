from hv1 import *; from cds import *
AZ='''template <class T> struct Az { T* d; int n; int c; Az() : d(0), n(0), c(0x80000000) {} Az(int k) { d = (T*)TM->al(k * sizeof(T), 24); n = k; c = k; } Az(const Az& o) : d(0), n(0), c(0x80000000) { *this = o; } ~Az() { if (c >= 0) TM->de(d, (c & 0x3fffffff) * sizeof(T), 24); } int cap() const { return c & 0x3fffffff; } T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; }
  static void cpy(T* d, const T* s, int n) { for (int i = 0; i < n; i++) d[i] = s[i]; }
  Az& operator=(const Az& o) { if (cap() < o.n) { if (c >= 0) TM->de(d, cap() * sizeof(T), 24); d = (T*)TM->al(o.n * sizeof(T), 24); c = o.n | (c & 0x40000000); } n = o.n; cpy(d, o.d, n); return *this; } };
'''
t=H('01057264','01057194','010572f4','010571c4',27)+'''
struct Fv { float x, y, z, w; };
'''+AZ+'''
void fit(int m, const Az<Fv>& P, Az<float> K, int z, int p, float tol, int& nn, Az<float>& U, Az<Fv>& Q) __asm__("fn_00fa9758");
void wfit(int n, const float* par, const Fv* pts, int p, float tol, int* nk, float* kn, int* nc, Fv* ct) {
  Az<Fv> P(n); Az<float> K(n); for (int i = 0; i < n; i++) { K[i] = par[i]; P[i] = pts[i]; }
  Az<Fv> Q; Az<float> U; int nn; fit(n - 1, P, K, 0, p, tol, nn, U, Q);
  *nc = nn + 1; *nk = p + nn + 2; for (int i = 0; i < *nc; i++) ct[i] = Q[i]; for (int i = 0; i < *nk; i++) kn[i] = U[i]; }
// as ._Z4wfitiPKfPK2FvifPiPfS4_PS1_ 00fb5628
'''
if __name__=='__main__': go('00fb5628',t,w=190,m=60)

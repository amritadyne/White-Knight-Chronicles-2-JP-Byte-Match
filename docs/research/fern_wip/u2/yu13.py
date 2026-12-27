from alt import *
for a,nm in (('00abb03c','Scheduler cache'),('00ab8cd4','RAM cache')):
 s=open(S+'/keep/hj_%s.cpp'%a).read(); c='if (!g_0141c61c_) stub_00ab8b9c(p, "%s");'%nm
 I='''
static inline bool q1() { if (g_0141c61c_) return true; return false; }
static inline bool q2() { if (!g_0141c61c_) return false; return true; }
static inline int q3() { if (!g_0141c61c_) return -1; return 0; }
static inline void sx(Fc* p, const char* n) { if (!n || g_0141c61c_) return; stub_00ab8b9c(p, n); }
static inline void* q4() { return (void*)(u32)g_0141c61c_; }
void f('''
 L=['if ((int)g_0141c61c_ <= 0) X','if (g_0141c61c_ < 1) X','if (!q1()) X','if (!q2()) X','if (q3() < 0) X','sx(p, "%s");'%nm,'if (!q4()) X','if (!(void*)(u32)g_0141c61c_) X','if (g_0141c61c_ != 1) X','do { if (g_0141c61c_) break; X } while (0);','{ int v = g_0141c61c_; if (v <= 0) X }','while (!g_0141c61c_) { X break; }','switch (g_0141c61c_) { case 0: X break; default: break; }','switch (g_0141c61c_) { case 0: X }','for (; !g_0141c61c_; ) { X break; }','if (g_0141c61c_ == 0) goto l; m: ']
 V=[s.replace('\nvoid f(',I).replace(c,x.replace('X','stub_00ab8b9c(p, "%s");'%nm)) for x in L[:-1]]
 tail=s[s.index(c)+len(c):s.rindex('}')]
 V.append(s.replace(c+tail,L[-1]+tail+' return; l: stub_00ab8b9c(p, "%s"); goto m; '%nm))
 run(a,V,500)

from alt import *
for a,nm in (('00ab8cd4','RAM cache'),('00abb03c','Scheduler cache')):
 s=open(S+'/keep/hj_%s.cpp'%a).read(); c='if (!g_0141c61c_) stub_00ab8b9c(p, "%s");'%nm; assert c in s
 I='\nstatic inline void sx(Fc* p, const char* n) { if (g_0141c61c_) return; stub_00ab8b9c(p, n); }\nstatic inline void sy(Fc* p, const char* n) { if (!g_0141c61c_) stub_00ab8b9c(p, n); }\nstatic inline bool q() { return g_0141c61c_; }\nstatic inline void sz(Fc* p, const char* n) { if (q()) return; stub_00ab8b9c(p, n); }\nvoid f('
 V=[]; tail=s[s.index(c)+len(c):s.rindex('}')]
 for d in ('extern u8 g_0141c61c_;','extern bool g_0141c61c_;','extern s8 g_0141c61c_;','extern volatile bool g_0141c61c_;'):
  t=s.replace('extern u8 g_0141c61c_;',d).replace('\nvoid f(',I)
  for x in (c,'sx(p, "%s");'%nm,'sz(p, "%s");'%nm,'if (g_0141c61c_ == 1) ; else stub_00ab8b9c(p, "%s");'%nm): V.append(t.replace(c,x))
  V.append(t.replace(c,c.replace('stub','{ stub').replace(');','); '+tail+' return; }')))
  V.append(t.replace(c+tail,'if (g_0141c61c_) { '+tail+' return; } stub_00ab8b9c(p, "%s"); '%nm+tail))
 run(a,V,500)

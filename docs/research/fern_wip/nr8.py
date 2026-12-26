import nr7; from nr7 import *
F.clear(); LAB=[]
T2=['int er = -1; ... if (r == er) { %s } return r;'%ER,'if (__builtin_expect(r == -1, 1)) { %s } return r;'%ER,'if (r != -1) { return r; } else { %s return r; }'%ER,'if (r == -1) goto e; return r; e: %s return r;'%ER,'if (__builtin_expect(r != -1, 0)) return r; %s return r;'%ER,'while (r == -1) { %s break; } return r;'%ER,'do { if (r != -1) break; %s } while (0); return r;'%ER,'if (r == -1) { lerr("x4392"); } return r;','switch (r) { case -1: %s } return r;'%ER,'bool k = r != -1; if (!k) { %s } return r;'%ER,'if (r > -2 && r < 0) { %s } return r;'%ER,'if (ck(r)) return r; %s return r;'%ER,'if ((u32)r == 0xffffffffu) { %s } return r;'%ER]
fn='static inline void lerr(const char* m) { fn_00c6b7a8(fn_00c61740(co, m)); }\nstatic inline bool ck(int r) { if (r == -1) return false; return true; }\n'
for bi,b in enumerate(BO):
  for ti,t in enumerate(T2):
    if '...' in t: d,t=t.split('... '); 
    else: d=''
    x=b.replace('CM2',CM2).replace('CM',CM).replace('A1',A1).replace('A2',A2).replace('PR',PR)
    LAB.append((bi,ti)); C('00b87b1c','PvS_iPKcb',HA+fn+'int f(void* p, void* q, int m, const char* s, bool b) { %s%s%s%s }'%(C0,d,x,t))
if __name__=='__main__':
  r=par('00b87b1c',F['00b87b1c'],100); print([(x[0],LAB[int(re.search(r'_(\d+)\.cpp',x[2])[1])-900]) for x in r[:30]])

import nr6; from nr6 import *
F.clear()
CM='fn_00bcdc70(s, "GTF", 3)'; CM2='fn_00bcdc70(s, "DDS", 3)'
ER='fn_00c6b7a8(fn_00c61740(co, "x4392"));'
TA=['if (r == -1) { %s } return r;'%ER,'if (r != -1) return r; %s return r;'%ER,'if (r != -1) return r; %s return -1;'%ER,'if (__builtin_expect(r == -1, 1)) { %s } return r;'%ER,'if (r != -1) goto e; %s e: return r;'%ER,'if (r < 0) if (r == -1) { %s } return r;'%ER]
BO=['int r; if (!CM) { A1 } else if (CM2) { PR r = -1; } else { A2 } ','int r; if (CM) { if (CM2) { PR r = -1; } else { A2 } } else { A1 } ','int r = -1; if (!CM) { A1 } else if (!CM2) { A2 } else { PR } ','int r; if (!CM) { A1 } else if (!CM2) { A2 } else { r = -1; PR } ','int r = -1; if (!CM) { A1 } else { if (CM2) { PR } else { A2 } } ']
for b in BO:
  for t in TA:
    for c in (C0,):
      for bt in ('s','fmt'):
        x=b.replace('CM2',CM2).replace('CM',CM).replace('A1',A1).replace('A2',A2).replace('PR',PR)
        if bt=='fmt': x=x.replace('s[0]','*s')
        C('00b87b1c','PvS_iPKcb',HA+'int f(void* p, void* q, int m, const char* s, bool b) { %s%s%s }'%(c,x,t))
if __name__=='__main__': par('00b87b1c',F['00b87b1c'],100)

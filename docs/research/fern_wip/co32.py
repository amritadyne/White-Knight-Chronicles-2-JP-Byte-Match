from co31 import *
CO={'A':'({ u32 z = c; 0 < z; })','B':'({ const u32& z = c; 0 < z; })','C':'({ u32 o = 0; o < (u32)c; })','D':'({ const u32& o = 0; o < (u32)c; })','E':'({ const int& o = 0; o != c; })','F':'({ bool b = c != 0; b; })','G':'({ const int& z = c; z != 0; })','H':'({ int b = 0 < (u32)c; b == 1; })','I':'!(c == 0)','J':'({ u32 z = c; ({ const u32& y = z; 0 < y; }); })','K':'(u64)(u32)c > 0','L':'(c | 0)','M':'(u32)c >= 1','N':'({ const u32 z = c; const int& w = z; w != 0; })','O':'({ u32 o = 0, z = c; const u32& q = o; const u32& r = z; q < r; })'}
for k in CO: LPS['w'+k]='for (c = l - f; %s; ) { s.resize(c); @@ }'%CO[k]
if __name__=='__main__':
  J=[]
  for k in CO:
    for a in '1':
      for q in 'ab':
        for e in (0,1):
          for t in ('uiii','uiuu','iiuu','iuuu','uuuu'):
            for r in ('J','0'):
              try: J.append((m25(a,q,'0',e,t,'w'+k,r=r),a+q+str(e)+t+k+r))
              except AssertionError: pass
  print(len(J)); runj2(J,top=26)

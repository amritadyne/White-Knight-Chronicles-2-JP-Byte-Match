from co31 import *
AS.update({'c1':'c = @; int k = c; if (^) break;','c2':'c = @; const int& k = c; if (^) break;','c3':'c = @; const int k = (int)c; const int& kk = k; if (^) break;','c4':'c = @; if (^) break;','c5':'const u32& y = @; c = y; int k = y; if (^) break;','c6':'const u32& y = @; c = y; const int& k = y; if (^) break;','c7':'u32 y = @; c = y; int k = y; if (^) break;','c8':'const u32 y = @; int k = y; c = y; if (^) break;'})
CMP.update({'1':'s.size() >= (u32)k','2':'(int)s.size() >= k','3':'s.size() >= (u32)(int)c','4':'({ u32 z = s.size(); int y = c; z >= (u32)y; })','5':'({ int y = c; s.size() >= (u32)y; })','6':'({ const int& y = c; s.size() >= (u32)y; })','7':'Bs<E>::ge(s.size(), (int)c)','8':'({ const u32& z = s.size(); const int& y = c; z >= (u32)y; })'})
if __name__=='__main__':
  J=[]
  for a in ('c1','c2','c3','c5','c6','c7','c8'):
    for q in 'ab1gA' : 
      for i in '0r':
        for e in (0,1):
          for r in 'J0': J.append((m24(a,q,i,e,'iuuu','g',r=r),a+q+i+str(e)+r))
  for q in '345678':
      for i in '0r':
        for e in (0,1):
          for r in 'J0': J.append((m24('c4',q,i,e,'iuuu','g',r=r),'c4'+q+i+str(e)+r))
  print(len(J)); runj2(J,top=22)

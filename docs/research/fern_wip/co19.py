from co18 import *
TT.update({'l1':'u32 k = @; c = k; if (s.size() >= k) break;','l2':'int k = @; c = k; if (({ const int& z_ = k; s.size() >= (u32)z_; })) break;','l3':'c = @; int k = c; if (({ const int& z_ = k; s.size() >= (u32)z_; })) break;',
'l4':'c = @; u32 k = s.size(); if (({ const u32& z_ = k; z_ >= c; })) break;','l5':'c = @; if (({ const u32& y_ = s.size(); const u32& z_ = c; y_ >= z_; })) break;','l6':'u32 k; c = k = @; if (({ const u32& z_ = k; s.size() >= z_; })) break;','l7':'u32 k; k = c = @; if (({ const u32& z_ = k; s.size() >= z_; })) break;',
'l8':'const u32& k = @; if (s.size() >= k) { c = k; break; } c = k;','l9':'u32 k = @; bool z = s.fits(k); c = k; if (z) break;','lA':'u32 k = @; bool z = s.fits(k); if (z) { c = k; break; } c = k;','lB':'struct { u32 c; } w; w.c = @; c = w.c; if (s.size() >= w.c) break;','lC':'struct { u32 c; } w; w.c = @; c = w.c; if (s.fits(w.c)) break;','lD':'struct { u32 c; } w = { @ }; c = w.c; if (s.size() >= w.c) break;'})
def fe(s):
  try: o=[re.sub(r'\s+',' ',x.strip()) for x in O_(s)]
  except Exception: return None
  j=';'.join(o); h=[]
  for m in re.finditer(r'(?:(?:mr r3,r\d+|li r4,1|li r5,0|mr (r[123]\d),(r[123]\d));){4}bl',j): 
    if m.group(1): h.append(m.group(1))
  return (len(h), any('li %s,0'%x in o for x in h), 'cmp', ms(s))
if __name__=='__main__':
  J=[(m16(t,'0',i,'a','t','0',0,e,0),t+i+str(e)) for t in TT for i in IN for e in (0,1)]
  print(len(J))
  with ThreadPoolExecutor(4) as p: R=list(p.map(lambda j:fe(j[0]),J))
  d=defaultdict(list)
  for r,j in zip(R,J):
    if r: d[r].append(j[1])
  print(sum(r is None for r in R))
  for k in sorted(d,key=lambda k:(-k[0],k[3]))[:30]: print(k,len(d[k]),d[k][:9])

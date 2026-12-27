import pz4
from pz4 import *
h=h.replace('static inline bool s1','struct Bf { char a[256]; };\nstatic inline bool s1',1).replace('@SG) { @V','@SV',1).replace('p == d','p == @d').replace('rt(d, p)','rt(@d, p)').replace('rt(char* d, char*& p) { if (p == @d)','rt(char* d, char*& p) { if (p == d)')
o1['SG']=['']; o1['V']=['']
sv=[]
for sg,al in (('const char* s, Bf* d',('char* p = d->a; char* e = p + 256;','char* p = d->a; char* e = d->a + 256;','char* p = d->a; char* e = (char*)(d + 1);')),('const char* s, void* d',('char* p = (char*)d; char* e = p + 256;',)),('const char* s, u8* d',('char* p = (char*)d; char* e = p + 256;','char* p = (char*)d; char* e = (char*)d + 256;'))):
  for x in al:
    for s2,q in ((sg,'const char* q = s; '),(sg.replace('const char*','const u8*'),'const char* q = (const char*)s; '),(sg.replace('const char*','const void*'),'const char* q = (const char*)s; ')):
      for w in (q+x,x+' '+q): sv.append((s2+') { '+w,'d->a' if 'Bf' in sg else '(char*)d'))
o1['SV']=sv
o1['T']+=["if (((const char*)s)[1] == ':' && al(((const char*)s)[0])) return false;"]; o1['T']=o1['T'][::-1]
def g5(c):
    c=dict(c); a_,d=c.pop('SV')
    global h
    s=g4(dict(c,LP=c['LP'],SG='',V='')) 
    return s
import pz3 as _p
_p.h=h
def g5(c):
    c=dict(c); a_,d=c.pop('SV')
    s=g4(c).replace('@SV',a_)
    i=s.index(a_); t=s[i:]
    for x,y in (('p == d','p == '+d),('d == p',d+' == p'),('p > d','p > '+d),('p <= d','p <= '+d),('rt(d,','rt('+d+',')): t=t.replace(x,y)
    return s[:i]+t.replace('@d',d)
if __name__=='__main__': desc(a,o1,g5,100)

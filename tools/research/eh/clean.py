# clean.py ADDR...: drops leftover search noise (dummy unions, stc_ stores, odd types) from exact drafts while they stay exact
import sys,re; sys.path.insert(0,'tools/research/eh'); from nsc import ns
for a in sys.argv[1:]:
  fn='build/uk/%s.cpp'%a; s=open(fn).read()
  if ns(s): print(a,'not exact'); continue
  n=0
  H=re.search(r'template <class T, class U> static inline void stc_.*\n',s)
  def ok(v):
    global s,n
    if v!=s and ns(v)==0: s=v; n+=1; return True
  ok(re.sub(r'union \{ (?:u8|s8|char|bool) u\d+_\d+(?:_\d+)?; ([^{};]+;) \};',r'\1',re.sub(r'union \{ ([^{};]+;) (?:u8|s8|char|bool) u\d+_\d+(?:_\d+)?; \};',r'\1',s)))
  for P in (r'union \{ (?:u8|s8|char|bool) u\d+_\d+(?:_\d+)?; ([^{};]+;) \};',r'union \{ ([^{};]+;) (?:u8|s8|char|bool) u\d+_\d+(?:_\d+)?; \};'):
    p=0
    while 1:
      m=re.compile(P).search(s,p)
      if not m: break
      if not ok(s[:m.start()]+m[1]+s[m.end():]):
        v=s[:m.start()]+'union { '+m[1]+' };'+s[m.end():]
        ok(v); p=m.start()+8
  p=0
  while 1:
    m=re.compile(r' stc_\(([^;]*), ([^;,]*)\);').search(s,p)
    if not m: break
    if not ok(s[:m.start()]+' %s = %s;'%(m[1],m[2])+s[m.end():]): p=m.end()
  H=re.search(r'template <class T, class U> static inline void stc_.*\n',s)
  if H and s.count('stc_(')<=2: ok(s.replace(H[0],''))
  open(fn,'w').write(s); print(a,'cleaned',n,s.count('stc_('),len(re.findall(r'u\d{3,}_\d',s)))

import sys; sys.path.insert(0,__import__('os').environ['S']+'/u2')
exec(open(__import__('os').environ['S']+'/u2/base6.py').read())
import glob
BS=['static inline %s le(int x) { return ((x >> 24) & 0xff) | ((x >> 8) & 0xff00) | ((x << 8) & 0xff0000) | (x << 24); }\n'%r for r in ('int','u32')]
BS+=['static inline int le(u32 r) { int x = r; return ((x >> 24) & 0xff) | ((x >> 8) & 0xff00) | ((x << 8) & 0xff0000) | (x << 24); }\n']
n=0
for p in sorted(glob.glob(S+'/keep/hj_00[ab]*.cpp')):
  s=open(p).read(); a=p[-12:-4]
  if '<< 24' not in s and '<<24' not in s: continue
  if os.path.exists(S+'/gm/u2_%s.cpp'%a): continue
  m=re.search(r'static inline [^\n;{]*\b(\w+)\(u32 (\w+)\) \{[^\n}]*<< 24[^\n}]*\}\n?',s)
  print(a,m and m[0][:140] or [l for l in s.split('\n') if '<< 24' in l][0][:160])
  if m:
    v=[s]+[s.replace(m[0],b.replace(' le(',' %s('%m[1])) for b in BS]
    sc,D=__import__('bat').score(a,v); print('  ',sc)
    b=min(range(len(sc)),key=lambda i:sc[i])
    if sc[b]==0: open(S+'/gm/u2_%s.cpp'%a,'w').write(v[b])
    elif sc[b]<sc[0]: open(p,'w').write(v[b])

import re,os
t=open('build/heron/LLall.txt').read().split('\n== ')
done=set(f[:8] for f in os.listdir('build/try/ti/done')); m=set(l.split()[0].replace('0x','') for l in open('build/check.log') if ' MATCH ' in l)
sk=set(open('build/heron/skip.txt').read().split())
for b in t:
  h=b.split('\n',1)[0].lstrip('= ').split()
  if len(h)<2 or not re.fullmatch('[0-9a-f]{8}',h[0]): continue
  a=h[0]
  if a in done or a in m or a in sk or int(a,16)>=0xa1ff20 or a.lstrip('0') in m: continue
  L=b.split('\n')[1:40]
  if any(re.search(r'lwz r\d+,60\(r',x) for x in L) and any('bctrl' in x for x in L): print(h[1],a,os.path.exists('build/heron/uk/%s.cpp'%a))

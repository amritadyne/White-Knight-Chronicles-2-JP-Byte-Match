import re,sys
# dmp.py FILE SYM : order of issue per block
t=open(sys.argv[1]).read(); i=t.index(sys.argv[2]); t=t[i:]; j=t.find(';; Function',10); t=t[:j if j>0 else None]
for b in re.split(r';;   -- basic block ',t)[1:]:
  h=b[:30].split('--')[0]; pr=dict(re.findall(r'^;;\s+(\d+)\s+-?\d+\s+\d+\s+\d+\s+(\d+)\s',b,re.M))
  l=re.findall(r'^;;\s+(\d+)-->\s+(\d+)\s+(.*?)\s*:',b,re.M)
  print('##',h); print(' | '.join('%s:%s/%s %s'%(c,u,pr.get(u),x[:44]) for c,u,x in l))

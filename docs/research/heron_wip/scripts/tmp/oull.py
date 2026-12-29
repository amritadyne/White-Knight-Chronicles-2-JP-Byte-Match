# labelled one-line-per-block listing of OUR code: oull.py ADDR [flags...]
import re,subprocess,sys
a=sys.argv[1]
o=subprocess.run(['python3','tools/try.py','build/heron/uk/%s.cpp'%a,'-d']+(sys.argv[2:] or ['-O2']),capture_output=True,text=True).stdout
R=[]
for l in o.split('\n'):
  if '|' in l:
    r=l.split('|')[1].strip(); r=re.sub(r'^[0-9a-f]{8} ','',r).split('#')[0].strip()
    if r: R.append(r)
P=re.compile(r'([0-9a-f]+) <\.fn_\w+\+0x([0-9a-f]+)>')
T=set()
J=[i for i,r in enumerate(R) if r.startswith('bctr')]
for j in J:
  k=j+1
  while k<len(R) and R[k].startswith('.long'): T.add(j+1+int(R[k].split()[1],16)//4); k+=1
for r in R:
  if r[0]=='b' and not r.startswith(('bl ','bctr')):
    m=P.search(r)
    if m: T.add(int(m.group(2),16)//4)
O=''
for i,r in enumerate(R):
  if i in T: O+='\n%d: '%i
  if re.match(r'(std r(1[4-9]|2\d|3[01]),\d+\(r1\)|ld r(1[4-9]|2\d|3[01]),\d+\(r1\)|nop|mtlr|mflr|blr|\.long|addi r1,r1|stdu)',r): continue
  r=re.sub(r'clrldi (r\d+,r\d+),32',r'ext \1',r); r=re.sub(r'clrlwi (r\d+,r\d+),(\d+)',lambda m:'zxw %s,%d'%(m.group(1),32-int(m.group(2))),r)
  r=re.sub(r'<REL24 \.(\w+)>',r'\1',P.sub(lambda m:'-> %d'%(int(m.group(2),16)//4) if r[:3]!='bl ' else '',r)).replace(' <TOC16 .toc','toc<').replace('cr7,','')
  O+=re.sub(r'\s+',' ',r)+' | '
print(O)

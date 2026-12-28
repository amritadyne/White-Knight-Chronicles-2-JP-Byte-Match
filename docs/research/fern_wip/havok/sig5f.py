import re
def sig(c):
  cp={'r7':'r7'}; out=[]; gt=ow=tn=None; z=[]
  n=0
  for l in c:
    m=re.match(r'mr (r\d+),(r\d+)$',l)
    if m and m[2] in cp and n<60: cp[m[1]]=m[1]
    m=re.match(r'clrldi (r\d+),r7,32',l)
    if m and n<60: cp[m[1]]='z'
    n+=1
    m=re.match(r'lwz (r\d+),0\((r\d+)\)',l)
    if m and m[2] in cp and m[2] not in('r8','r9','r3','r4','r5','r6'): z.append('L'+cp[m[2]])
    m=re.match(r'lwz r5,16\((r\d+)\)',l)
    if m: z.append('O'+cp.get(m[1],'?'))
    m=re.match(r'addi r\d+,(r\d+),3120',l)
    if m: z.append('T'+cp.get(m[1],'?'))
  mp={}; o=[]
  for q in z:
    r=q[1:]; mp.setdefault(r,'ABCDEFGH'[len(mp)] if r not in('r7','z','?') else r); o.append(q[0]+mp[r])
  return ' '.join(o)

import os,re,difflib,sys
L=open(os.environ['S']+'/t2').read().split('\n')[1:]
n=lambda x:re.sub(r'\b[rfv]\d+\b','R',x)
A=[l[4:30].strip() for l in L if l]; B=[l[32:].strip() for l in L if l]
sm=difflib.SequenceMatcher(None,[n(x)[:22] for x in A],[n(x)[:22] for x in B],autojunk=False); k=0
for t,a,b,c,d in sm.get_opcodes():
  if t!='equal': k+=max(b-a,d-c); (len(sys.argv)<2) and print(a,A[a:b],'=>',B[c:d])
print('total',k)

"""nop.py FILE FLAGS : first places where instruction (operand-stripped) streams of try.py -d differ"""
import subprocess,sys
o=subprocess.run(['python3','tools/try.py',*sys.argv[1:],'-d'],capture_output=True,text=True).stdout.split('\n'); print(o[0])
A=[];B=[]
for l in o[1:]:
  a,_,b=l.partition('|'); A.append(a[2:].split('#')[0].split()[1:2]+a[2:].split()[2:3]); B.append(b.split('#')[0].split()[1:2])
k=0
for i,(a,b) in enumerate(zip(A,B)):
  if a[:1]!=b[:1]: print('\n'.join(o[i-2:i+4])); print('..'); k+=1
  if k>4: break

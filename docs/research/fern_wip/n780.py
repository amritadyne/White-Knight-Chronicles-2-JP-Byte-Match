import os,sys,subprocess,glob,collections; S=os.environ['S']; sys.path.insert(0,S); from n776 import *
cc=glob.glob('tools/ppu-gcc/bin/*g++')[0]
def calls(t):
  p=subprocess.run([cc,'-O2','-maltivec','-mabi=altivec','-Iinclude','-S','-x','c++','-','-o','-'],input=t.encode(),capture_output=True).stdout.decode()
  q=p[p.index('\n._ZNK11Ng_0103d1107getifldEPcR11Ii_0103d110S2_jRK2Lo:'):]; q=q.split('.size')[0]
  return collections.Counter(re.findall(r'\tbl (\S+)',q)),re.findall(r'\tbl (\S+)',q)
if __name__=='__main__':
  b=calls(ch('a','1','0','J',0))[0]
  for o,n in (('J',366),('J',372),('D',350),('D',360),('K',364),('d',330),('d',339),('k',330)):
    c=calls(ch('a','1','0',o,n)); print(o,n,dict(c[0]-b),dict(b-c[0]))
  print(c[1])

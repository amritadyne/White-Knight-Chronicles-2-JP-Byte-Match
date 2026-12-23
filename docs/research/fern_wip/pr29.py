exec(open('/tmp/claude-0/s/551377546439/scratchpad/pr2.py').read().split('P=iter')[0])
import re
s=rd(0x439820); T={'0':s}
i=s.index('u8 m = '); j=s.index('r->list = (It*)')
b=s[i:j]; print(b)
b0=re.sub(r'(int|u32) (z|q) = [^;]*;','',b).strip()+' '
Z=dict(a='u32 z = m * 8; ',b='int z = m * 8; ',c='u32 z = (u32)m << 3; ',d='u32 z = sizeof(It) * m; ',e='u64 z = m * 8; ',f='unsigned long z = m * sizeof(It); ')
for k,z in Z.items():
  for mt,m0 in (('u8 m = ','u8'),('int m = (u8)','int'),('u32 m = (u8)','u32'),('int m = 0xff & ','and')):
    x=b0.replace('u8 m = ',mt)
    T[k+m0]=s[:i]+x+z+s[j:]
    T[k+m0+'x']=s[:i]+x+re.sub(r'\bm\b','c',z.replace('= m','= m'))+s[j:] if 0 else s[:i]+x+s[j:].replace(', z,',', '+z.split(' = ')[1].rstrip('; ')+',').replace(', z)',', '+z.split(' = ')[1].rstrip('; ')+')')
    T[k+m0+'i']=(s[:i]+x.replace(mt,'int c = fn_00041b4c(a++); ').replace('int c = fn_00041b4c(a++); fn_00041b4c(a++);','int c = fn_00041b4c(a++); '+mt+'c;')+z+s[j:])
fam.sv(0x439820,T,4)

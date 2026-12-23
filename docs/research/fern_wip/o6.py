import o5; from o5 import *
s=dict(F['00b27f08'])['fn_00b2e380']; F.clear()
for n in (1,2,3): F.setdefault('00b27f08',[]).append((str(n),'void stub_pad() { %s }\n'%('__asm__ volatile ("nop"); '*(n-1))+s))
if __name__=='__main__': main()
F['00b27f08']=[(l+'e',s.replace('\n// as','\nvoid stub_end() {}\n// as')) for l,s in F['00b27f08'] if l=='2']
s=dict(F['00b27f08'])['2e']; F.clear()
i=s.index('void put('); j=s.index('\n',i); 
print(s[i:j][:300])
m=re.search(r'void put\(u16 k\) \{ if \(k != 0xffff\) \{ if \(c\) \{ c--; fl\[c\] = k; \} else __asm__ volatile \("tw 31,1,1"\); \} \}',s)
s=s[:m.start()]+'void put(u16 k) { if (k != 0xffff && c != 0) { c--; fl[c] = k; } else __asm__ volatile ("tw 31,1,1"); }'+s[m.end():]
F['00b27f08']=[('0',s)]

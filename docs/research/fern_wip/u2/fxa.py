import sys,re
N={0:0,4:1,8:2,12:3}
for f in sys.argv[1:]:
    s=open(f).read(); L=re.findall(r'// as \S+ ([0-9a-f]{8})',s); a=int(L[0],16); m=a&15
    if len(L)>1 or not m or 'mod 16' in s: continue
    n='// the function starts at %d mod 16 in the original file\n__asm__(".text%s\\n");\n'%(m,'\\n\\tnop'*N[m])
    i=s.index('#include'); open(f,'w').write(s[:i]+n+s[i:])

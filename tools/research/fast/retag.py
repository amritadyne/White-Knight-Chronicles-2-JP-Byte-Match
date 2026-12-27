# retag.py FILES: fix each "// as SYM ADDR" to a symbol the file really defines (nearest name)
import re,sys,os,subprocess,glob,difflib
G=[p for p in glob.glob('tools/ppu-gcc/**/ppu-lv2-g++',recursive=True)] or subprocess.run("find -L tools/ppu-gcc -name 'ppu-lv2-g++'",shell=True,capture_output=True,text=True).stdout.split()
B=subprocess.run("find -L tools/ppu-gcc -type d -name 4.1.1 -path '*libexec*'",shell=True,capture_output=True,text=True).stdout.split()[0]
for p in sys.argv[1:]:
    s=open(p).read(); r=subprocess.run([G[0],'-B'+B+'/','-Iinclude','-O2','-S','-o','-',p],capture_output=True,text=True)
    D=set(re.findall(r'^(\._?[\w$]+):',r.stdout,re.M)); 
    if r.returncode: print(p,'COMPILE',r.stderr[:200]); continue
    def f(m):
        if m[1] in D: return m[0]
        k=re.match(r'\._Z\d+\w|\._ZN\w+?E',m[1]); c=[d for d in D if d.startswith(m[1][:5])]
        n=difflib.get_close_matches(m[1],c,1,0.3)
        print(os.path.basename(p),m[2],m[1],'->',n or 'NONE'); return '// as %s %s'%(n[0],m[2]) if n else m[0]
    t=re.sub(r'// as (\S+) ([0-9a-f]{8})',f,s)
    if t!=s: open(p,'w').write(t)

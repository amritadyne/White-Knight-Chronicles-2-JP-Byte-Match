import sys,re; sys.path.insert(0,'tools')
import bat
for a in sys.argv[1:]:
    a=int(a,16); n=0
    for l in open('config/symbols.txt'):
        pass
    import fx
    try: n=len(bat.target('%08x'%a))*4
    except Exception as e: n=0x300
    print('%08x (%x): '%(a,n)+'; '.join(f'{x&0xfff:x} '+re.sub(r'\s*#.*','',t) for x,t in bat.parse(bat.dump('orig/EBOOT.elf',a,a+n)) if not re.match(r'(std|ld) r(1[4-9]|2[0-9]|3[01]),\d+\(r1\)|nop|m[tf]lr',t)))

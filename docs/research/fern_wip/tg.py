import bat,sys,re
for a in sys.argv[1:]:
    T=[t for t in bat.target(a) if not re.match(r'm[ft]lr|(std|ld) r(1[4-9]|2\d|3[01]),\d+\(r1\)|std r2,40',t)]
    L=bat.parse(bat.dump('orig/EBOOT.elf',int(a,16),int(a,16)+4*len(bat.target(a))+200)); 
    bl=[re.sub(r'\s*[#<].*','',t).split()[-1] for _,t in L if t.startswith('bl ')]; 
    n=0;o=[]
    for t in T:
        if t=='bl': t='bl '+bl[n].replace('0x',''); n+=1
        o.append(t)
    print('==',a,'; '.join(o))

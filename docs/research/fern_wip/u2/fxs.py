import tryd,sys,re
for f in sys.argv[1:]:
    s=open(f).read(); a=re.findall(r'// as \S+ ([0-9a-f]{8})',s)[0]; r=tryd.score(a,[s],['-O3'])[0]; print(a,r[0],'; '.join(r[1])[:400])

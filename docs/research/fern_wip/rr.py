# rr.py JOBSFILE HOURS: round robin of climb.py over lines "ADDR GEN OUT"; the file is read again every round
import sys,subprocess,time
END=time.time()+3600*float(sys.argv[2]); S='/tmp/claude-0/s/551377546439/scratchpad/'
stale={}
while time.time()<END:
    ran=0
    for l in open(sys.argv[1]).read().split('\n'):
        if not l.strip() or l[0]=='#': continue
        a,g,o=l.split(); 
        r=subprocess.run(['python3',S+'climb.py',a,S+g,o,'1.5'],capture_output=True,text=True).stdout.split('\n')
        e=[x for x in r if x.startswith('end')]; 
        if e and stale.get(a)!=e[0].split()[1]: stale[a]=e[0].split()[1]; print(time.strftime('%H:%M'),a,e[0],flush=True)
        ran=1
    if not ran: time.sleep(20)

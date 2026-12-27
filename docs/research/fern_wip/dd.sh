# dd.sh file flags... : normalized diff of the first function
f=$1; shift
python3 tools/try.py $f -d "$@" 2>&1 | awk -F'|' 'NR<2{print} NR>1{a=substr($1,12,30);b=substr($2,11,34);x=a;y=b;gsub(/ +$/,"",x);gsub(/ +$/,"",y);gsub(/ *#.*/,"",x);gsub(/ *#.*/,"",y);gsub(/,[0-9]+.r2.$/,",T",x);gsub(/,[0-9]+.r2. .*$/,",T",y);gsub(/,[0-9]+.r2.$/,",T",y); if(x!=y && x !~ /^bl? /&& x !~ /^b[a-z]+ /) print NR": "x" | "y}' | head -${N:-40}

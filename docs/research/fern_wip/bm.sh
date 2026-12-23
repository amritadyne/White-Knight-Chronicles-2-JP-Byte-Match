cd /home/user/bmtree; WKC2_JOBS=${J:-3} WKC2_BEAM_GROUP=${G:-24} WKC2_BEAM_INSTALL=0 WKC2_BEAM_HOURS=${3:-2} WKC2_BEAM_FAR=0.7 python3 tools/beam.py $1 -o $2 > $2.out 2>&1; tail -2 $2.out

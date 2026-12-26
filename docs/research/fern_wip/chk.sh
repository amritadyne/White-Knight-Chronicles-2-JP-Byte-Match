for a in "$@"; do echo "$a $(grep -c "^$a.*MATCH" /home/user/land/build/check.log)"; done

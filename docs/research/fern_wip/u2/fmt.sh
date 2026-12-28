tr '>' '\n' | sed 's/;/\n/g' | cut -c1-60 | paste -sd'~' | sed 's/~ /; /g' | tr '~' '\n' | cut -c1-260

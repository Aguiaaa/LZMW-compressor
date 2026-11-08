#!/bin/bash

# Check if two or three arguments are provided
if [ "$#" −lt 2 ] || [ "$#" −gt 3 ] ; then

    echo "Usage : $0 <entree> <sortie> [ b ] "
    exit 1
fi

python3 "$(dirname "$0")/../src/compresser.py" "$@"
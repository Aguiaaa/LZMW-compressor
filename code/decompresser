#!/bin/bash

# Check if two or three arguments are provided
if [ "$#" -ne 2 ]; then
    echo "Usage : $0 <entree> <sortie> "
    exit 1
fi

python3 "$(dirname "$0")/src/decompresser.py" "$@"
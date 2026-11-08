#!/ bin / bash

# Check i f two o r t h r e e arguments a r e p ro vid ed
if [ "$#" −lt 2 ] || [ "$#" −gt 3 ] ; then

    echo "Usage : $0 <entree> <sortie> [ b ] "
    exit 1
fi

python3 "$(dirname "$0")/../src/compresser.py" "$@"
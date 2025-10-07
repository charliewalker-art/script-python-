#!/bin/bash

echo "Programmes utilisant plus de 5 Mo de RAM :"
echo "-----------------------------------------"
# Affiche la liste des processus avec la RAM utilisée en Mo
# et filtre ceux qui utilisent plus de 5 Mo
ps -eo pid,comm,rss --sort=-rss | awk '
NR==1 {
    print "PID\tProgramme\tRAM (Mo)"
    next
}
{
    ram_mb = $3 / 1024
    if (ram_mb > 1)
        printf "%s\t%s\t%.2f\n", $1, $2, ram_mb
}'

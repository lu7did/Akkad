#!/bin/sh
<<<<<<< Updated upstream
python ../../src/fics_uci.py --json ../../data/fics_picoSargon.json \
       --retry 60 \
       --user guest \
       --config ../../etc/config_picoSargon.yml \
=======
python ../../src/fics_uci.py --json /home/pi/chess/akkad/fics-uci/data/picoSargon.json \
       --retry 60 \
       --config /home/pi/chess/etc/config_picoSargon.yml \
>>>>>>> Stashed changes
       --ip_fics freechess.org --port_fics 5000 \
       --types blitz

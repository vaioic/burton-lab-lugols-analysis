# Run this script to test the color analysis on a single file
from shared import lugolquant

lugolquant.process_files(
    r"\\pn.vai.org\projects\burton\VARI CORE GENERATED DATA\OIC\Oocyte glycogen staining\QuPath projects\lugols embryos 04132026\gsy1 con 04132026\export",
    r"../processed/20260917_Missing",
)

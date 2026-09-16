# Run this script to test the color analysis on a single file
from shared import lugolquant

lugolquant.process_files(
    r"\\pn.vai.org\projects\burton\VARI CORE GENERATED DATA\OIC\Oocyte glycogen staining\Data\Timecourse_Feb 2026\lugols NaCl timecourse 02192026\wt 0 hr 300mM 20192026\qupath_wt_0h\export",
    r"../processed/20260915_Dev",
)


#- Core makefile provides the following commands:
# -----------------------------------------------------------
# gds: generate gds/<CELL>.gds
# cdl: generate cdl/<CELL>.cdl
# xsch: generate xsch/<CELL>.spice
# lvs: Check cdl/<CELL>.cdl versus ../design/<LIB>/<CELL>.mag
# lpe: Extract parasitics lpe/<CELL>.spi
# drc: Run design rule checks on ../design/<LIB>/<CELL>.mag
# -----------------------------------------------------------

PREFIX=
LIB=REY_TEMP_SKY130A
CELL=REY_TEMP

#- The gates of the digital block, for LVS. They are not in a schematic
VERILOG_FILE=../rtl/REYTEMP_CTRL.pnl.v

#- Provide cells you want to check for the lvsall drcall commands
CELLS = REY_TEMP tt_um_rey_temp_analogicus

include ../tech/make/core.make

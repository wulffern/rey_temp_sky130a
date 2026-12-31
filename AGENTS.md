# AGENTS.md

This is `rey_temp_sky130a`, an analog IP in SkyWater 130 nm (sky130A), made from the
REY template in `tech_sky130A`. Its top level is a TinyTapeout 1x1 tile.
See `README.md` for what the IP does, its signals and its parameters.

The flow: schematic and symbol in xschem, simulation in ngspice through
cicsim, layout in magic, then DRC, LVS and parasitic extraction. The
tutorial at <https://analogicus.com/aic2027/sky130nm_tutorial> walks through
it on one cell.

# The repository

| Path                                              | What                                                    |
|:--------------------------------------------------|:--------------------------------------------------------|
| `design/REY_TEMP_SKY130A/REY_TEMP.*`                          | The IP's main cell: schematic, symbol, layout           |
| `design/REY_TEMP_SKY130A/tt_um_rey_temp_analogicus.*`         | TinyTapeout top level, wraps `REY_TEMP`                  |
| `design/REY_TR_SKY130A`, `design/REY_ATR_SKY130A` | Shared cell and transistor libraries (symlinks). Never edit |
| `tech/`                                           | Symlink to `tech_sky130A`: make files, scripts. Never edit |
| `work/`                                           | Layout and verification. Run make here                  |
| `sim/`                                            | Simulations, one folder per cell, made by cicsim        |
| `media/`                                          | Figures for the documentation                           |
| `.github/workflows/`                              | DRC, LVS, GDS and docs, run on every push to main       |
| `config.yaml`                                     | The repositories this IP depends on, for cicconf        |
| `info.yaml`                                       | Library, cell and documentation settings for CI         |

The TinyTapeout pins sit where `tech/tt/tt_block_1x1_pg.def` puts them.
Don't move them, and check with `make ttpins` (see Commands) after editing
the top level.

# Commands

In `work/` (`make help` lists all; `make -n <target>` shows what one does):

```sh
make xview                                   # xschem
magic ../design/REY_TEMP_SKY130A/REY_TEMP.mag            # layout
make drc cdl lvs                             # check REY_TEMP, the default
make lpe                                     # extract parasitics
# The TinyTapeout top level: check it, then its pin positions
make drc cdl lvs CELL=tt_um_rey_temp_analogicus
make ttpins CELL=tt_um_rey_temp_analogicus
```

`CELLS` in `work/Makefile` lists the cells to check; add new ones there.

In `sim/`, make a simulation folder for a cell once, then run it:

```sh
cicsim simcell REY_TEMP_SKY130A REY_TEMP ../tech/cicsim/cell_spice/template.yaml
cd REY_TEMP
make typical     # one corner
make all         # all corners and Monte Carlo
make summary     # README.md with the results
```

The testbench is `tran.spi`, the measurements `tran.meas`, and the
specification `tran.yaml`. Set `VIEW=Lay` in the folder's `Makefile` to
simulate the extracted layout instead of the schematic. iverilog and
verilator are installed for digital parts.

If the cicsim, cicwave or cicpy MCP tools are available, use them to read
results and plot, rather than guessing from the files.

# Rules

- Follow the rules for analog blocks in `../cpdk/RULES.md`: power down, matching,
  gates and layout.
- Never edit files behind the symlinks in `design/` or `tech/`; they belong
  to other repositories.
- Every number in a README or document must come from a simulation in this
  repository.
- Don't commit or push unless asked.

# Gotchas

- `PDK_ROOT` must point at the sky130A PDK. For install problems, see
  `aicex/tests/AGENTS.md`; `make doctor` and `make check` there find most
  of them.
- A cell that passes locally but fails in GitHub Actions is often a `.mag`
  whose `use` line lost its library path. It must read
  `use REYATR_NCH_4C5F0 REYATR_NCH_4C5F0_0 ../REY_ATR_SKY130A`, with the
  `../REY_ATR_SKY130A` at the end.
- LVS fails when a layout label differs from the schematic port name.
- The LVS action in CI checks the `cell` in `info.yaml` only. Check the top
  level locally.
- Magic's `save` rewrites the whole `.mag` file. Save before `make drc`, and
  expect a large diff.
- `.gitignore` ignores generated files. Force-add simulation results you
  want to keep: `git add -f sim/REY_TEMP/results/*.html`.
- To see why an action failed: `gh run list`, then
  `gh run view <id> --log-failed`.

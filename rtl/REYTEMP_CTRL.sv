//- REYTEMP_CTRL: runs one measurement of REY_TEMP, and weighs the bitstream.
//-
//- AUTO low: the pins of the sensor come straight from the pins of the chip.
//-
//- AUTO high: a START powers up the sensor, runs the four states of CHOP and
//- SWAP, adds up the bitstream with a triangular window in each, and powers down.
//- SEL_REF is still a pin: one measurement gives fa or fb.
//-
//-     f = result / (states * 65792) * fclk / 2,   states = 4, or 64 with LONG
//-
//- LONG, CHOP and SWAP must stand still while BUSY is high.
//-
//- DONE stays high until START goes low. The result is on data while DONE is
//- high, one byte at a time: CHOP and SWAP choose which.
`default_nettype none

module REYTEMP_CTRL #(
    parameter int LOGW   = 9,    // a window is 2^LOGW clocks
    parameter int SETTLE = 64,   // clocks between a new state and its window
    parameter int W      = 22    // bits in the result
) (
    input  wire        clk,
    input  wire        rst_n,
    //- from the pins of the chip
    input  wire        auto_i,
    input  wire        start_i,
    input  wire        long_i,
    input  wire        pwrup_i,
    input  wire        chop_i,
    input  wire        swap_i,
    input  wire        sd_i,
    //- to and from the sensor
    input  wire        bs,
    output wire        pwrup,
    output wire        chop,
    output wire        swap,
    output wire        sd,
    //- to the pins of the chip
    output wire        busy,
    output wire        done,
    output wire  [7:0] data,
    output wire  [7:0] oe,
    output wire  [3:0] mon
);

  localparam logic [LOGW:0] FIRST = (LOGW + 1)'(2**LOGW - SETTLE);

  logic [1:0]    auto_q, start_q;
  logic          run_q, done_q, bs_q;
  logic [LOGW:0] cnt_q;    // the window is where the top bit is high
  logic [5:0]    step_q;   // {round, chop, swap}
  logic [W-1:0]  sum_q;

  wire auto_on = auto_q[1];
  wire start   = auto_on & start_q[1] & ~run_q & ~done_q;
  wire next    = &cnt_q;
  wire last    = (&step_q[1:0]) & ((&step_q[5:2]) | ~long_i);

  //- The sampler and this block have the same clock but not the same clock tree,
  //- so the bit is taken on the other edge
  always_ff @(negedge clk) bs_q <= bs;

  always_ff @(posedge clk or negedge rst_n)
    if (!rst_n) begin
      auto_q  <= '0;
      start_q <= '0;
      run_q   <= 1'b0;
      done_q  <= 1'b0;
      cnt_q   <= FIRST;
      step_q  <= '0;
    end else begin
      auto_q  <= {auto_q[0], auto_i};
      start_q <= {start_q[0], start_i};
      if (!auto_on) begin
        run_q  <= 1'b0;
        done_q <= 1'b0;
      end else if (run_q) begin
        cnt_q <= next ? FIRST : cnt_q + 1'b1;
        if (next) begin
          step_q <= step_q + 1'b1;
          run_q  <= ~last;
          done_q <= last;
        end
      end else if (start) begin
        run_q  <= 1'b1;
        cnt_q  <= FIRST;
        step_q <= '0;
      end else if (!start_q[1]) begin
        done_q <= 1'b0;
      end
    end

  //- The window: 1, 2, 3 up to half of it, and down again
  wire [LOGW-2:0] slope  = cnt_q[LOGW-1] ? ~cnt_q[LOGW-2:0] : cnt_q[LOGW-2:0];
  wire [LOGW-1:0] weight = {1'b0, slope} + 1'b1;

  //- No reset: a start clears it
  always_ff @(posedge clk)
    if (start) sum_q <= '0;
    else if (run_q & cnt_q[LOGW] & bs_q) sum_q <= sum_q + W'(weight);

  //- Only one of CHOP and SWAP changes at a time
  assign pwrup = auto_on ? run_q : pwrup_i;
  assign chop  = auto_on ? run_q & step_q[1] : chop_i;
  assign swap  = auto_on ? run_q & (step_q[1] ^ step_q[0]) : swap_i;
  assign sd    = auto_on ? run_q : sd_i;

  //- The pins of the result stand still during a measurement
  wire [23:0] result = 24'(sum_q);
  wire [7:0]  part   = chop_i ? result[23:16] : swap_i ? result[15:8] : result[7:0];
  assign data = part & {8{done_q}};
  assign oe   = {8{auto_on}};
  assign busy = run_q;
  assign done = done_q;
  assign mon  = {2'b00, chop, swap};

endmodule
`default_nettype wire

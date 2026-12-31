//- Model of REY_TEMP: the frequencies come from the same equations as the
//- circuit, the sampler is the gates of REYTEMP_SD.
`timescale 1 ns / 1 fs
`default_nettype none

module REY_TEMP(
                input wire  PWRUP_1V8,
                input wire  SEL_REF_1V8,
                input wire  CHOP_1V8,
                input wire  SWAP_1V8,
                input wire  SD_1V8,
                input wire  CK_1V8,
                input wire  VDD_1V8,
                input wire  VSS,
                output wire OSC_TEMP_1V8,
                output wire BS_1V8
`ifdef ANA_TYPE_REAL
                ,input real temperature
                ,input real offset
                ,input real mismatch
`endif
                );

   real             k_q = 8.617333262145179e-05;
   //- 15.3 kohm units, six in R1 and 18 more in R2
   real             r1 = 15.3e3*6;
   real             r2 = 15.3e3*18;
   //- Drawn capacitor, and what the comparator and the switches add. With
   //- it the frequency at 25 C is that of the schematic
   real             cap = 317.6e-15;
   real             t_kelvin, vc, dv, i_osc, vos, err, dt;
   logic            osc = 0;

   always begin
      if(PWRUP_1V8) begin
         t_kelvin = 273.15 + temperature;
         vc = k_q*t_kelvin*(2.35 - 3*$ln(t_kelvin)) + 1.12;
         dv = k_q*t_kelvin*$ln(64);
         vos = CHOP_1V8 ? -offset : offset;
         i_osc = SEL_REF_1V8 ? (vc + vos)/(r1 + r2) : (dv + vos)/r1;
         //- a threshold mismatch matters most at low current, so it does not
         //- cancel between the two levels of SEL_REF
         err = 1 + mismatch*$sqrt(1.2e-6/i_osc);
         i_osc = SWAP_1V8 ? i_osc/err : i_osc*err;
         dt = cap*vc/i_osc*1e9;
         #(dt) osc = ~osc;
      end
      else begin
         osc = 0;
         @(posedge PWRUP_1V8);
      end
   end

   //- Sampler
   logic q1 = 0, q2 = 0, q3 = 0, q4 = 0;
   wire  ck = CK_1V8 & SD_1V8;
   always_ff @(posedge ck) begin
      q1 <= osc;
      q2 <= q1;
      q3 <= q2;
      q4 <= q2 ^ q3;
   end
   assign BS_1V8 = q4;
   assign OSC_TEMP_1V8 = osc & ~SD_1V8;

endmodule
`default_nettype wire

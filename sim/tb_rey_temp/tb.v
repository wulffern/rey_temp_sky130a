`timescale 1 ns / 1 fs

//- Plays the MCU: for each temperature, hold the eight states and store the
//- bitstream of each.
module test;
   parameter real FS = 16e6;
   parameter      NBITS = 16384;

   real      temperature = -40;
   real      offset = 5e-3;
   real      mismatch = 0.04;
   logic     ck = 0, pwrup = 0, sel = 0, chop = 0, swap = 0;
   wire      osc, bs;
   integer   file, s, i;
   logic [NBITS-1:0] bits;

   always #(0.5e9/FS) ck = ~ck;

   REY_TEMP dut(.PWRUP_1V8(pwrup), .SEL_REF_1V8(sel), .CHOP_1V8(chop), .SWAP_1V8(swap),
                .SD_1V8(1'b1), .CK_1V8(ck), .VDD_1V8(1'b1), .VSS(1'b0),
                .OSC_TEMP_1V8(osc), .BS_1V8(bs),
                .temperature(temperature), .offset(offset), .mismatch(mismatch));

   initial begin
      file = $fopen("tb.csv", "w");
      while(temperature < 126) begin
         pwrup = 1;
         for(s = 0; s < 8; s = s + 1) begin
            {sel, chop, swap} = s[2:0];
            #3000;
            for(i = 0; i < NBITS; i = i + 1) begin
               @(negedge ck) bits[NBITS-1-i] = bs;
            end
            $fwrite(file, "%f,%0d,%0d,%0d,%h\n", temperature, sel, chop, swap, bits);
         end
         pwrup = 0;
         #1234.5 temperature = temperature + 7.5;
      end
      $finish;
   end
endmodule

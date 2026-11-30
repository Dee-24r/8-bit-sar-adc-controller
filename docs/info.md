## How it works

This is an 8-bit successive approximation register (SAR) controller for an analog-to-digital converter (ADC). It works with an external comparator and an R–2R digital-to-analog converter (DAC).

When START is high on a rising clock edge while the controller is idle, it makes its first guess by setting bit 7 to 1 and all other bits to 0. This gives a trial code of 10000000 (128). The DAC converts that code into a trial voltage equal to half the reference voltage. The comparator compares the analog input voltage with the trial voltage and sends its answer back to the controller. If the comparator output is high, the controller keeps the trial bit. If it’s low, the controller clears it.

The controller repeats this process for bits 6 through 0. Each time, it temporarily sets the next bit to 1 while preserving the bits it has already decided. After eight comparisons, DONE pulses high and DAC_CODE holds the final 8-bit number representing the input voltage.

## How to test

In simulation, drive CMP_IN high whenever the target code is >= the current DAC_CODE, otherwise drive it low! Reset the controller, pulse START for one clock cycle, and check DAC_CODE when DONE goes high!

For a hardware test, connect uo[7:0] to the external DAC. Connect the analog input to the comparator's positive input and the DAC trial voltage to the comaparator's negative input. Connect the comparator's digital output to ui[1] (which is CMP_IN). Pulse ui[0] (START), and read uo[7:0] when uio[0] (DONE) goes high!

## External hardware

- An 8-bit R-2R resistor ladder DAC driven by uo[7:0]
- A potentiometer that supplies the analog input voltage (VIN)
- A voltage comparator with VIN on its +ive input and the ladder output VDAC on its -ive input! The comparator digital output connects to ui[1] (CMP_IN). And must be something readable as a 0 or 1.
- A common ground connecting the controller board, DAC, comparator, and potentiometer.
# 8-bit SAR ADC

This repo contains verilog code and tests for my 8-bit Successive Approximation Register Analog-to-Digital Converter (SAR ADC) ASIC.

![alt text](images/gds_render.png)

## What's an SAR-ADC?

An ADC is a device that converts a continuous analog signal (e.g voltage from a sensor or knob) into a digital number that a digital system can read.

A Successive Approximation Register Analog-to-Digital Converter (SAR ADC) does this using a binary search algorithm where it tests each bit from the most significant bit to the least significant bit. Each bit produces a corresponding voltage (I'll explain below) using a Digital-to-Analog Converter (DAC), and a comparator checks whether the input voltage is greater than or equal to it. Based on the comparator's feedback, the controller decides whether to keep the bit as a 1 or reset it to 0, before moving to the next bit. 

#### CONCEPT EXPLANATION AND LOGIC FLOW

Our flow consists of three main things:

- an R-2R ladder Digital to Analog Converter (DAC). This is a connection of resistors that uses only two resistance values, one of which is twice the first, to convert a binary number (like 10101010) into a voltage!

- a comparator that compares two figures, but only works with analog values, which is why we have our DAC to convert codes in the first place!

- and lastly, we have the logic for the SAR ADC which repetitively approximates the voltage by switching on bits to generate a digital code starting from the MSB!

**NOTES/FACTS:**

**Bits**

We have 8 bits (0, 1, 2, ... 7), and therefore 2^8 = 256 possible digital numbers that can represent the incoming voltage. Bit 7, our most significant bit, corresponds to 128 (half of 256), bit 6 corresponds to 64 (half of 128), down to bit 0, which corresponds to the value 1. These all add up to 256.

**R-2R DAC**
Inside the R-2R DAC, the resistors are arranged in a repeating "ladder-like" (idk why they call it that) pattern using only the two resistors R, and 2R (twice R's resistance).

A chain of R resistors form the main horizontal chain of the ladder leading to the output, while individual 2R resistors branch off each R-R connection, and connect to each of the 8-digital pins (voltage source) plus one final 2R resistor tied to GND at the end.

We have a reference voltage VREF, which is the maximum voltage above 0V (GND) that our system can measure. In our DAC, 8 digital pins feed into the R-2R resistor ladder, with each pin switching to VREF when its bit is 1 and to 0V when off.

Because of the way the R-2R resistors are arranged, each bit contributes half as much voltage as the one before it. So bit 7 adds half of VREF when on, bit 6 adds half of that, and so on down to bit 0.

The DAC then outputs a sum voltage (named VDAC in my code) produced by all the active bits.

So if we have 10000011, for instance, (bits 7, 1, and 0 on), it means we have a digital value of 128 + 2 + 1 = 131. Think of it as 131/256 * VREF, even though the actual circuit doesn't do this direct calculation.

**The flow of logic is this:**

When you turn a knob or send a signal, the input voltage (VIN in my code) is sent to the comparator. Once the SAR ADC Controller gets a START signal, it starts "guessing"! It begins by putting on the MSB, which is 7 in our case and corresponds to 128, which our DAC translates to half our VREF. This value gets sent to the comparator. The comparator compares the values. If VIN >= VDAC, the comparator outputs CMP_IN = 1, which tells the ADC controller to keep the bit on. If less, CMP_IN = 0, and ADC changes that bit to 0. It then moves on to the next bit, turns it on, and sends a value of the combined voltage from both visited pins to the comparator(regardless of if the first was turned off). If combined voltage VDAC < VIN, then keep the second bit on, and if not turn it off. It does this for all bits down to bit 0. Once it's DONE (another signal in my code), the ADC outputs the bit-code of 8-bits as DAC_CODE, and that is our digital value that corresponds to the input analog value! (Remmeber this is an ADC, it converts analog to digital values).

## Backstory and credits

I am doing this program through Hack Club, a not-for-profit community of teenage builders, that is funding my designed ASIC! Check out [asic.hackclub.com](https://asic.hackclub.com) for more info!

My design is built using the [Tiny Tapeout template](https://github.com/TinyTapeout/ttgf-verilog-template)! [Tiny Tapeout](https://tinytapeout.com/) is an educational program that makes it possible for individuals to get their own ASICs produced without paying a million dollars :)

Why I built an ADC? Was gonna build an asic for HackClub asic, a friend mentioned an ADC, I tought it sounded cool, I researched a bit into it, and I really just kinda went w it.

#### What's NEXT?

Right now, I'm using an external comparator and DAC because they deal with analog inputs which this Tiny Tapeout template doesn't manage. If I'm able to sort things out soon enough, I'll finish an all-on-chip ASIC (meaning the comparator and DAC will all be on the same asic chip - which I already started by the way) and get it in for my Hack Club asic submission.

I saw a few other makes for this smae asic project on the HC slack, and apparently some people be making CPUs *opens her eyes wide *! Just wait till I'm donw w exams bro :) Defo gonna give that a shot!

## Tiny Tapeout Pinout 

## Waveform Images

## How to run

To run the RTL simulation:

```sh
make -B
```

#### How to view the waveform file

Using GTKWave

```sh
gtkwave tb.fst tb.gtkw
```

Using Surfer

```sh
surfer tb.fst
```
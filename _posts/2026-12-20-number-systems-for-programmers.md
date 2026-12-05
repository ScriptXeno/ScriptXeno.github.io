---
title: "Number Systems for Programmers: Binary, Hex and Decimal Explained"
description: "Binary, hex and decimal are one idea in three notations. Convert between them by hand, read CSS colours and hex dumps, and avoid two's complement bugs."
author: aligohar
guest: true
date: 2026-12-20 09:00:00 +0530
categories: [Developer Platforms, Technology]
tags: [developer education, developer productivity, number systems, binary, hexadecimal, debugging]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-20-number-systems-for-programmers-images@main/2026-12-20-number-systems-for-programmers.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-20-number-systems-for-programmers-images@main/thumb-800w.webp
  alt: "The number 45 written three ways: 101101 in binary, 0x2D in hex and 45 in decimal, with the binary digits grouped into nibbles"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
---
You read hexadecimal every working day. It's in your CSS colours, your memory addresses, your Git hashes, your error codes. Binary shows up in permissions, flags and network masks. And decimal is what the humans on your team expect in the UI. Three number systems, one codebase, and most developers convert between them by guessing or quietly hoping the value is small.

Here's the secret nobody states plainly: binary, hex and decimal are the same numbers in different notation. There is exactly one idea underneath all three. Once it clicks, conversions stop being a lookup task and become a ten-second mental habit.

> *Guest post by Ali Gohar, a software developer. ScriptXeno's edits were limited to house style.*

## Key takeaways

- Every base works the same way: each position is worth the base raised to a power. Decimal positions are worth 1, 10, 100; binary positions are worth 1, 2, 4, 8; hex positions are worth 1, 16, 256.
- One hex digit is exactly four bits (a "nibble"), so a byte is always two hex digits. That single fact is why colours, addresses and hex dumps are written in hex.
- Negative numbers in fixed-width storage use two's complement: −5 in a byte is `11111011` (`0xFB`). Read as unsigned, the same byte is 251. The bits don't change; the interpretation does.
- Most "impossible" low-level bugs, like values wrapping around or `010` not being ten, are base or width mistakes, not logic mistakes.

## One idea, three costumes: place value

Think about how you read 4,372. Without noticing, you compute 4×1000 + 3×100 + 7×10 + 2×1. Each position is worth ten times the one to its right. That's all a "base" is: the multiplier between positions.

Binary swaps the multiplier to 2. The positions in an 8-bit byte are worth:

| Position | 8th | 7th | 6th | 5th | 4th | 3rd | 2nd | 1st |
|---|---|---|---|---|---|---|---|---|
| Worth | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |

So reading `101101` is the same habit as reading 4,372. You just add up the positions that hold a 1:

`101101` = 32 + 8 + 4 + 1 = **45**

That's binary-to-decimal conversion, in full. No algorithm, no app. If a bit is on, add its weight; if it's off, skip it.

Going the other way, decimal to binary, you repeatedly divide by 2 and keep the remainders. For 45:

```text
45 ÷ 2 = 22, remainder 1
22 ÷ 2 = 11, remainder 0
11 ÷ 2 = 5,  remainder 1
 5 ÷ 2 = 2,  remainder 1
 2 ÷ 2 = 1,  remainder 0
 1 ÷ 2 = 0,  remainder 1
```

Read the remainders from the bottom up: `101101`. Same number we started with, which is how you know the method is honest.

For anything longer than a byte, doing this by hand is slow and one slipped remainder ruins the result. For long values I use a [free binary converter](https://toolifyhub.tools/tools/binary-converter) that shows binary, decimal, hex and octal side by side as you type and traces the division steps, so you can see why the answer is what it is. It runs entirely in the browser, which matters when the value you're converting is something you'd rather not paste into a stranger's server.

## Hex is binary with the boring parts removed

Hexadecimal is base 16. It needs sixteen digit symbols, so after 0 to 9 it borrows letters: A = 10, B = 11, C = 12, D = 13, E = 14, F = 15.

Why do programmers love it? Because 16 is 2⁴. One hex digit corresponds to exactly four binary bits, a unit called a nibble, and a byte (8 bits) is therefore always exactly two hex digits, from `00` to `FF`.

That makes binary to hex conversion almost insultingly simple: group the bits in fours, starting from the right, and translate each group on its own. Take our friend `101101`:

1. Pad to a multiple of four: `0010 1101`
2. `0010` = 2, `1101` = D
3. So 101101₂ = `0x2D` = 45₁₀

No division, no arithmetic, just grouping. The `0x` prefix is how C, Java, JavaScript, Python, Rust and most other languages say "hex follows". CSS uses `#` instead, which brings us to where you'll use this most.

## Where hex earns its keep: CSS colours

Every hex colour is three bytes wearing a trench coat. `#FF5733` splits into three pairs, one per channel:

- `FF` = 255 red (full strength)
- `57` = 87 green
- `33` = 51 blue

Each pair runs from `00` (0, none of that channel) to `FF` (255, full amount). Mix 255 red with a little green and less blue and you get that familiar burnt orange.

Two shortcuts worth knowing. The three-digit form doubles each digit, so `#F53` means `#FF5533`. And the eight-digit form adds an alpha (transparency) pair at the end: `80` hex is 128, almost exactly half of 255, so `#FF573380` is that same orange at roughly 50% opacity.

Once you see colours as three numbers, debugging a "wrong shade" stops being guesswork: if a button looks too blue, you know which pair to lower.

## Where hex earns its keep: memory, dumps and addresses

Nobody writes memory addresses in decimal, and after one look at the alternative you'll understand why. The address `0xDEADBEEF` is 3,735,928,559 in decimal and thirty-two digits in binary. In hex it's eight characters, and each pair of characters is one byte you can point at.

Hex dumps, the wall of numbers you get from tools like `xxd`, follow the same logic. Each byte is two hex digits, and character data reveals itself once you know the codes: the bytes `57 69 6B 69`, for instance, are the characters W, i, k, i, because `0x57` is "W", `0x69` is "i", and `0x6B` is "k". Spotting words inside a dump is a genuinely useful skill when a file format or protocol misbehaves.

The same pattern repeats everywhere: a MAC address is 48 bits written as twelve hex digits, and an IPv6 address is eight groups of four hex digits. Learn to read one, and you've learned to read all of them.

## A detour through octal: permissions and flags

Unix file permissions are the one place base 8 still runs the show. Each permission digit covers three bits (read, write, execute), so the digits map cleanly:

- `7` = `111` = `rwx` (read, write, execute)
- `5` = `101` = `r-x` (read and execute, no write)
- `6` = `110` = `rw-` (read and write, no execute)

So `chmod 755` reads as `rwxr-xr-x`: the owner can do everything, everyone else can read and run the file. `644` is `rw-r--r--`. Once you see the bits, the numbers stop being magic incantations you copy from Stack Overflow.

Bit flags use the same thinking in hex. Programmers pack yes/no options into a single byte and test them with masks: `0xF0 & 0x3C` gives `0x30`, because AND keeps only the bits set in both. And `1 << 10` (one shifted ten places) is 1024, which is why a binary kilobyte, strictly a kibibyte (KiB), is 1024 bytes.

## Negative numbers: two's complement

Bits have no minus sign, so how does a byte store −5? The near-universal answer is two's complement, and the recipe is mechanical:

1. Write +5 in 8 bits: `00000101`
2. Flip every bit: `11111010`
3. Add 1: `11111011`

So −5 is `11111011`, or `0xFB`. Here's the part that causes real bugs: read as an unsigned byte, `11111011` is 251. Same eight bits, two completely different numbers. Whether a byte means −5 or 251 is not stored in the byte; it's a decision made by the type in your code.

This is also why ranges are lopsided. An 8-bit signed value runs from −128 to +127, not −127 to +127: zero takes one of the 256 patterns, leaving 128 negative values and 127 positive ones. The pattern `10000000` is −128, the one value whose positive twin doesn't fit.

| Width | Unsigned range | Signed (two's complement) range |
|---|---|---|
| 8-bit | 0 to 255 | −128 to 127 |
| 16-bit | 0 to 65,535 | −32,768 to 32,767 |
| 32-bit | 0 to 4,294,967,295 | −2,147,483,648 to 2,147,483,647 |

When a sensor reading of 251 shows up where you expected −5, or a countdown jumps from 0 to 255, you are not looking at a hardware fault. You're looking at a signed/unsigned mismatch, and now you know exactly which one.

## Pitfalls that bite working programmers

**Reading hex as decimal.** `0x10` is sixteen. Worse, in a hex dump the plain characters `10` are also sixteen. Whenever a number looks suspiciously round, check which base the context is using.

**Silent overflow.** Fixed-width integers wrap. In an unsigned byte, 200 + 100 = 44, because 300 − 256 = 44. No error, no warning, just a wrong number that looks plausible. Languages differ in how much they protect you here, so know the width of the type you're adding into.

**The leading-zero trap.** In C and several languages that copied its syntax, an integer literal starting with 0 is octal: `010` is 8, not 10. JSON doesn't allow leading zeros at all. If a config value behaves like it's "off by a bit", check for a stray leading zero.

**Forgetting the radix.** JavaScript's `parseInt("11")` gives 11, but `parseInt("11", 2)` gives 3. String-to-number functions in most languages have a base parameter for a reason: pass it explicitly instead of relying on defaults and prefix-guessing.

**Assuming the tool agrees with you.** A debugger, a log line and your code may each display the same byte differently: hex here, signed decimal there. Before chasing a "corrupted value", convert every display to one base and compare. Half the time, the value was never wrong.

## Landmarks worth memorising

You don't need the whole conversion table in your head. These anchors cover most of what daily work throws at you:

- **Powers of two:** 2⁴ = 16, 2⁸ = 256, 2¹⁰ = 1024, 2¹⁶ = 65,536
- **Hex landmarks:** `0x10` = 16, `0x80` = 128, `0xFF` = 255, `0xFFFF` = 65,535
- **Character codes:** "A" = 65 = `0x41`, "a" = 97 = `0x61`. The 32-point gap between them is exactly one bit (bit 5), which is why case tricks work in low-level code.
- **The nibble table:** 8 = `1000`, A = `1010`, C = `1100`, F = `1111`. Learn these four and the rest are one step away.

## The short version

Decimal is for humans, binary is for hardware, and hex is the translator programmers hired so the two could talk. Every conversion you'll ever do is place value plus grouping: add the weights to read binary, divide by two to write it, group by four to get hex. Negative numbers are the same bits read through two's complement, and the classic bugs (wraparound, octal literals, signed/unsigned mixups) are all just base and width confusion.

---

**About the author:** Ali Gohar is a software developer and the founder of [ToolifyHub](https://toolifyhub.tools/){:rel="nofollow"}, a library of 60 free browser-based tools. He built the binary converter linked in this article and writes from hands-on experience.

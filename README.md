# python-mini-tools

A collection of standalone Python mini-tools (standard library only, no external dependencies).

- **Total tools:** 1008
- **Progress:** See [PROGRESS.md](PROGRESS.md) (1008 / 1008 tool PRs merged)

## Tools Index

| # | Tool | Description |
|---|------|-------------|
| 1 | [`a85-decode`](tools/a85-decode/) | Decode Ascii85 text back to UTF-8. |
| 2 | [`a85-encode`](tools/a85-encode/) | Encode text to Ascii85. |
| 3 | [`age-calculator`](tools/age-calculator/) | Calculate exact age in years, months, days, and next birthday countdown. |
| 4 | [`anagram-checker`](tools/anagram-checker/) | Check whether two words or phrases are anagrams. |
| 5 | [`angle-converter`](tools/angle-converter/) | Convert angles between degrees, radians, and gradians. |
| 6 | [`annulus-calc`](tools/annulus-calc/) | Calculate area of a ring (annulus) between two radii. |
| 7 | [`area-converter`](tools/area-converter/) | Convert area between sqm, sqkm, sqft, acre, and hectare. |
| 8 | [`ascii-banner`](tools/ascii-banner/) | Render simple ASCII boxed banner text for terminals. |
| 9 | [`ascii-char-code`](tools/ascii-char-code/) | Print ASCII/Unicode code point for each character in text. |
| 10 | [`atbash-cipher`](tools/atbash-cipher/) | Apply the Atbash mirror cipher to ASCII letters. |
| 11 | [`b16-decode`](tools/b16-decode/) | Decode Base16 text back to UTF-8. |
| 12 | [`b16-encode`](tools/b16-encode/) | Encode text to Base16 (uppercase hex). |
| 13 | [`b32-decode`](tools/b32-decode/) | Decode Base32 text back to UTF-8. |
| 14 | [`b32-encode`](tools/b32-encode/) | Encode text to Base32. |
| 15 | [`b64url-decode`](tools/b64url-decode/) | Decode URL-safe Base64 text. |
| 16 | [`b64url-encode`](tools/b64url-encode/) | Encode text to URL-safe Base64. |
| 17 | [`b85-decode`](tools/b85-decode/) | Decode Base85 text back to UTF-8. |
| 18 | [`b85-encode`](tools/b85-encode/) | Encode text to Base85. |
| 19 | [`band-name-gen`](tools/band-name-gen/) | Generate random indie band name ideas. |
| 20 | [`base-converter`](tools/base-converter/) | Convert integers between binary, octal, decimal, and hexadecimal (or any base 2-36). |
| 21 | [`base64-cli`](tools/base64-cli/) | Encode or decode strings using standard Base64. |
| 22 | [`bin-decode`](tools/bin-decode/) | Decode space-separated 8-bit binary strings to UTF-8 text. |
| 23 | [`bin-encode`](tools/bin-encode/) | Convert text characters to 8-bit binary strings. |
| 24 | [`bitwise-and`](tools/bitwise-and/) | Compute bitwise AND of two integers. |
| 25 | [`bitwise-lshift`](tools/bitwise-lshift/) | Compute left bit-shift (a << n). |
| 26 | [`bitwise-or`](tools/bitwise-or/) | Compute bitwise OR of two integers. |
| 27 | [`bitwise-rshift`](tools/bitwise-rshift/) | Compute right bit-shift (a >> n). |
| 28 | [`bitwise-xor`](tools/bitwise-xor/) | Compute bitwise XOR of two integers. |
| 29 | [`bmi-calculator`](tools/bmi-calculator/) | Calculate Body Mass Index (BMI) and category from weight and height. |
| 30 | [`caesar-cipher`](tools/caesar-cipher/) | Encrypt or decrypt text using the Caesar shift cipher. |
| 31 | [`calendar-cli`](tools/calendar-cli/) | Display a monthly or yearly terminal calendar. |
| 32 | [`card-deck-cli`](tools/card-deck-cli/) | Shuffle and draw cards from a standard 52-card playing deck. |
| 33 | [`case-converter`](tools/case-converter/) | Convert text between snake_case, camelCase, PascalCase, kebab-case, and Title Case. |
| 34 | [`char-frequency`](tools/char-frequency/) | Show character frequency histogram for text or a file. |
| 35 | [`chmod-converter`](tools/chmod-converter/) | Convert Unix file permissions between octal (755) and symbolic (rwxr-xr-x). |
| 36 | [`circle-calc`](tools/circle-calc/) | Calculate area and circumference of a circle. |
| 37 | [`code-to-char`](tools/code-to-char/) | Convert integer ASCII/Unicode code points to characters. |
| 38 | [`coin-flip`](tools/coin-flip/) | Flip one or more coins and display summary counts. |
| 39 | [`collatz-seq`](tools/collatz-seq/) | Generate the Collatz (3n+1) sequence and step count for a positive integer. |
| 40 | [`color-converter`](tools/color-converter/) | Convert colors between HEX and RGB formats. |
| 41 | [`compound-interest`](tools/compound-interest/) | Calculate compound interest growth over years. |
| 42 | [`cone-calc`](tools/cone-calc/) | Calculate volume, slant height, and surface area of a cone. |
| 43 | [`conv-angle-arcmin-to-arcsec`](tools/conv-angle-arcmin-to-arcsec/) | Convert angle from arcmin to arcsec. |
| 44 | [`conv-angle-arcmin-to-deg`](tools/conv-angle-arcmin-to-deg/) | Convert angle from arcmin to deg. |
| 45 | [`conv-angle-arcmin-to-grad`](tools/conv-angle-arcmin-to-grad/) | Convert angle from arcmin to grad. |
| 46 | [`conv-angle-arcmin-to-rad`](tools/conv-angle-arcmin-to-rad/) | Convert angle from arcmin to rad. |
| 47 | [`conv-angle-arcmin-to-turn`](tools/conv-angle-arcmin-to-turn/) | Convert angle from arcmin to turn. |
| 48 | [`conv-angle-arcsec-to-arcmin`](tools/conv-angle-arcsec-to-arcmin/) | Convert angle from arcsec to arcmin. |
| 49 | [`conv-angle-arcsec-to-deg`](tools/conv-angle-arcsec-to-deg/) | Convert angle from arcsec to deg. |
| 50 | [`conv-angle-arcsec-to-grad`](tools/conv-angle-arcsec-to-grad/) | Convert angle from arcsec to grad. |
| 51 | [`conv-angle-arcsec-to-rad`](tools/conv-angle-arcsec-to-rad/) | Convert angle from arcsec to rad. |
| 52 | [`conv-angle-arcsec-to-turn`](tools/conv-angle-arcsec-to-turn/) | Convert angle from arcsec to turn. |
| 53 | [`conv-angle-deg-to-arcmin`](tools/conv-angle-deg-to-arcmin/) | Convert angle from deg to arcmin. |
| 54 | [`conv-angle-deg-to-arcsec`](tools/conv-angle-deg-to-arcsec/) | Convert angle from deg to arcsec. |
| 55 | [`conv-angle-deg-to-grad`](tools/conv-angle-deg-to-grad/) | Convert angle from deg to grad. |
| 56 | [`conv-angle-deg-to-rad`](tools/conv-angle-deg-to-rad/) | Convert angle from deg to rad. |
| 57 | [`conv-angle-deg-to-turn`](tools/conv-angle-deg-to-turn/) | Convert angle from deg to turn. |
| 58 | [`conv-angle-grad-to-arcmin`](tools/conv-angle-grad-to-arcmin/) | Convert angle from grad to arcmin. |
| 59 | [`conv-angle-grad-to-arcsec`](tools/conv-angle-grad-to-arcsec/) | Convert angle from grad to arcsec. |
| 60 | [`conv-angle-grad-to-deg`](tools/conv-angle-grad-to-deg/) | Convert angle from grad to deg. |
| 61 | [`conv-angle-grad-to-rad`](tools/conv-angle-grad-to-rad/) | Convert angle from grad to rad. |
| 62 | [`conv-angle-grad-to-turn`](tools/conv-angle-grad-to-turn/) | Convert angle from grad to turn. |
| 63 | [`conv-angle-rad-to-arcmin`](tools/conv-angle-rad-to-arcmin/) | Convert angle from rad to arcmin. |
| 64 | [`conv-angle-rad-to-arcsec`](tools/conv-angle-rad-to-arcsec/) | Convert angle from rad to arcsec. |
| 65 | [`conv-angle-rad-to-deg`](tools/conv-angle-rad-to-deg/) | Convert angle from rad to deg. |
| 66 | [`conv-angle-rad-to-grad`](tools/conv-angle-rad-to-grad/) | Convert angle from rad to grad. |
| 67 | [`conv-angle-rad-to-turn`](tools/conv-angle-rad-to-turn/) | Convert angle from rad to turn. |
| 68 | [`conv-angle-turn-to-arcmin`](tools/conv-angle-turn-to-arcmin/) | Convert angle from turn to arcmin. |
| 69 | [`conv-angle-turn-to-arcsec`](tools/conv-angle-turn-to-arcsec/) | Convert angle from turn to arcsec. |
| 70 | [`conv-angle-turn-to-deg`](tools/conv-angle-turn-to-deg/) | Convert angle from turn to deg. |
| 71 | [`conv-angle-turn-to-grad`](tools/conv-angle-turn-to-grad/) | Convert angle from turn to grad. |
| 72 | [`conv-angle-turn-to-rad`](tools/conv-angle-turn-to-rad/) | Convert angle from turn to rad. |
| 73 | [`conv-area-acre-to-ha`](tools/conv-area-acre-to-ha/) | Convert area from acre to ha. |
| 74 | [`conv-area-acre-to-sqcm`](tools/conv-area-acre-to-sqcm/) | Convert area from acre to sqcm. |
| 75 | [`conv-area-acre-to-sqft`](tools/conv-area-acre-to-sqft/) | Convert area from acre to sqft. |
| 76 | [`conv-area-acre-to-sqin`](tools/conv-area-acre-to-sqin/) | Convert area from acre to sqin. |
| 77 | [`conv-area-acre-to-sqkm`](tools/conv-area-acre-to-sqkm/) | Convert area from acre to sqkm. |
| 78 | [`conv-area-acre-to-sqm`](tools/conv-area-acre-to-sqm/) | Convert area from acre to sqm. |
| 79 | [`conv-area-acre-to-sqyd`](tools/conv-area-acre-to-sqyd/) | Convert area from acre to sqyd. |
| 80 | [`conv-area-ha-to-acre`](tools/conv-area-ha-to-acre/) | Convert area from ha to acre. |
| 81 | [`conv-area-ha-to-sqcm`](tools/conv-area-ha-to-sqcm/) | Convert area from ha to sqcm. |
| 82 | [`conv-area-ha-to-sqft`](tools/conv-area-ha-to-sqft/) | Convert area from ha to sqft. |
| 83 | [`conv-area-ha-to-sqin`](tools/conv-area-ha-to-sqin/) | Convert area from ha to sqin. |
| 84 | [`conv-area-ha-to-sqkm`](tools/conv-area-ha-to-sqkm/) | Convert area from ha to sqkm. |
| 85 | [`conv-area-ha-to-sqm`](tools/conv-area-ha-to-sqm/) | Convert area from ha to sqm. |
| 86 | [`conv-area-ha-to-sqyd`](tools/conv-area-ha-to-sqyd/) | Convert area from ha to sqyd. |
| 87 | [`conv-area-sqcm-to-acre`](tools/conv-area-sqcm-to-acre/) | Convert area from sqcm to acre. |
| 88 | [`conv-area-sqcm-to-ha`](tools/conv-area-sqcm-to-ha/) | Convert area from sqcm to ha. |
| 89 | [`conv-area-sqcm-to-sqft`](tools/conv-area-sqcm-to-sqft/) | Convert area from sqcm to sqft. |
| 90 | [`conv-area-sqcm-to-sqin`](tools/conv-area-sqcm-to-sqin/) | Convert area from sqcm to sqin. |
| 91 | [`conv-area-sqcm-to-sqkm`](tools/conv-area-sqcm-to-sqkm/) | Convert area from sqcm to sqkm. |
| 92 | [`conv-area-sqcm-to-sqm`](tools/conv-area-sqcm-to-sqm/) | Convert area from sqcm to sqm. |
| 93 | [`conv-area-sqcm-to-sqyd`](tools/conv-area-sqcm-to-sqyd/) | Convert area from sqcm to sqyd. |
| 94 | [`conv-area-sqft-to-acre`](tools/conv-area-sqft-to-acre/) | Convert area from sqft to acre. |
| 95 | [`conv-area-sqft-to-ha`](tools/conv-area-sqft-to-ha/) | Convert area from sqft to ha. |
| 96 | [`conv-area-sqft-to-sqcm`](tools/conv-area-sqft-to-sqcm/) | Convert area from sqft to sqcm. |
| 97 | [`conv-area-sqft-to-sqin`](tools/conv-area-sqft-to-sqin/) | Convert area from sqft to sqin. |
| 98 | [`conv-area-sqft-to-sqkm`](tools/conv-area-sqft-to-sqkm/) | Convert area from sqft to sqkm. |
| 99 | [`conv-area-sqft-to-sqm`](tools/conv-area-sqft-to-sqm/) | Convert area from sqft to sqm. |
| 100 | [`conv-area-sqft-to-sqyd`](tools/conv-area-sqft-to-sqyd/) | Convert area from sqft to sqyd. |
| 101 | [`conv-area-sqin-to-acre`](tools/conv-area-sqin-to-acre/) | Convert area from sqin to acre. |
| 102 | [`conv-area-sqin-to-ha`](tools/conv-area-sqin-to-ha/) | Convert area from sqin to ha. |
| 103 | [`conv-area-sqin-to-sqcm`](tools/conv-area-sqin-to-sqcm/) | Convert area from sqin to sqcm. |
| 104 | [`conv-area-sqin-to-sqft`](tools/conv-area-sqin-to-sqft/) | Convert area from sqin to sqft. |
| 105 | [`conv-area-sqin-to-sqkm`](tools/conv-area-sqin-to-sqkm/) | Convert area from sqin to sqkm. |
| 106 | [`conv-area-sqin-to-sqm`](tools/conv-area-sqin-to-sqm/) | Convert area from sqin to sqm. |
| 107 | [`conv-area-sqin-to-sqyd`](tools/conv-area-sqin-to-sqyd/) | Convert area from sqin to sqyd. |
| 108 | [`conv-area-sqkm-to-acre`](tools/conv-area-sqkm-to-acre/) | Convert area from sqkm to acre. |
| 109 | [`conv-area-sqkm-to-ha`](tools/conv-area-sqkm-to-ha/) | Convert area from sqkm to ha. |
| 110 | [`conv-area-sqkm-to-sqcm`](tools/conv-area-sqkm-to-sqcm/) | Convert area from sqkm to sqcm. |
| 111 | [`conv-area-sqkm-to-sqft`](tools/conv-area-sqkm-to-sqft/) | Convert area from sqkm to sqft. |
| 112 | [`conv-area-sqkm-to-sqin`](tools/conv-area-sqkm-to-sqin/) | Convert area from sqkm to sqin. |
| 113 | [`conv-area-sqkm-to-sqm`](tools/conv-area-sqkm-to-sqm/) | Convert area from sqkm to sqm. |
| 114 | [`conv-area-sqkm-to-sqyd`](tools/conv-area-sqkm-to-sqyd/) | Convert area from sqkm to sqyd. |
| 115 | [`conv-area-sqm-to-acre`](tools/conv-area-sqm-to-acre/) | Convert area from sqm to acre. |
| 116 | [`conv-area-sqm-to-ha`](tools/conv-area-sqm-to-ha/) | Convert area from sqm to ha. |
| 117 | [`conv-area-sqm-to-sqcm`](tools/conv-area-sqm-to-sqcm/) | Convert area from sqm to sqcm. |
| 118 | [`conv-area-sqm-to-sqft`](tools/conv-area-sqm-to-sqft/) | Convert area from sqm to sqft. |
| 119 | [`conv-area-sqm-to-sqin`](tools/conv-area-sqm-to-sqin/) | Convert area from sqm to sqin. |
| 120 | [`conv-area-sqm-to-sqkm`](tools/conv-area-sqm-to-sqkm/) | Convert area from sqm to sqkm. |
| 121 | [`conv-area-sqm-to-sqyd`](tools/conv-area-sqm-to-sqyd/) | Convert area from sqm to sqyd. |
| 122 | [`conv-area-sqyd-to-acre`](tools/conv-area-sqyd-to-acre/) | Convert area from sqyd to acre. |
| 123 | [`conv-area-sqyd-to-ha`](tools/conv-area-sqyd-to-ha/) | Convert area from sqyd to ha. |
| 124 | [`conv-area-sqyd-to-sqcm`](tools/conv-area-sqyd-to-sqcm/) | Convert area from sqyd to sqcm. |
| 125 | [`conv-area-sqyd-to-sqft`](tools/conv-area-sqyd-to-sqft/) | Convert area from sqyd to sqft. |
| 126 | [`conv-area-sqyd-to-sqin`](tools/conv-area-sqyd-to-sqin/) | Convert area from sqyd to sqin. |
| 127 | [`conv-area-sqyd-to-sqkm`](tools/conv-area-sqyd-to-sqkm/) | Convert area from sqyd to sqkm. |
| 128 | [`conv-area-sqyd-to-sqm`](tools/conv-area-sqyd-to-sqm/) | Convert area from sqyd to sqm. |
| 129 | [`conv-data-b-to-gb`](tools/conv-data-b-to-gb/) | Convert data size from b to gb. |
| 130 | [`conv-data-b-to-gib`](tools/conv-data-b-to-gib/) | Convert data size from b to gib. |
| 131 | [`conv-data-b-to-kb`](tools/conv-data-b-to-kb/) | Convert data size from b to kb. |
| 132 | [`conv-data-b-to-kib`](tools/conv-data-b-to-kib/) | Convert data size from b to kib. |
| 133 | [`conv-data-b-to-mb`](tools/conv-data-b-to-mb/) | Convert data size from b to mb. |
| 134 | [`conv-data-b-to-mib`](tools/conv-data-b-to-mib/) | Convert data size from b to mib. |
| 135 | [`conv-data-b-to-tb`](tools/conv-data-b-to-tb/) | Convert data size from b to tb. |
| 136 | [`conv-data-b-to-tib`](tools/conv-data-b-to-tib/) | Convert data size from b to tib. |
| 137 | [`conv-data-gb-to-b`](tools/conv-data-gb-to-b/) | Convert data size from gb to b. |
| 138 | [`conv-data-gb-to-gib`](tools/conv-data-gb-to-gib/) | Convert data size from gb to gib. |
| 139 | [`conv-data-gb-to-kb`](tools/conv-data-gb-to-kb/) | Convert data size from gb to kb. |
| 140 | [`conv-data-gb-to-kib`](tools/conv-data-gb-to-kib/) | Convert data size from gb to kib. |
| 141 | [`conv-data-gb-to-mb`](tools/conv-data-gb-to-mb/) | Convert data size from gb to mb. |
| 142 | [`conv-data-gb-to-mib`](tools/conv-data-gb-to-mib/) | Convert data size from gb to mib. |
| 143 | [`conv-data-gb-to-tb`](tools/conv-data-gb-to-tb/) | Convert data size from gb to tb. |
| 144 | [`conv-data-gb-to-tib`](tools/conv-data-gb-to-tib/) | Convert data size from gb to tib. |
| 145 | [`conv-data-gib-to-b`](tools/conv-data-gib-to-b/) | Convert data size from gib to b. |
| 146 | [`conv-data-gib-to-gb`](tools/conv-data-gib-to-gb/) | Convert data size from gib to gb. |
| 147 | [`conv-data-gib-to-kb`](tools/conv-data-gib-to-kb/) | Convert data size from gib to kb. |
| 148 | [`conv-data-gib-to-kib`](tools/conv-data-gib-to-kib/) | Convert data size from gib to kib. |
| 149 | [`conv-data-gib-to-mb`](tools/conv-data-gib-to-mb/) | Convert data size from gib to mb. |
| 150 | [`conv-data-gib-to-mib`](tools/conv-data-gib-to-mib/) | Convert data size from gib to mib. |
| 151 | [`conv-data-gib-to-tb`](tools/conv-data-gib-to-tb/) | Convert data size from gib to tb. |
| 152 | [`conv-data-gib-to-tib`](tools/conv-data-gib-to-tib/) | Convert data size from gib to tib. |
| 153 | [`conv-data-kb-to-b`](tools/conv-data-kb-to-b/) | Convert data size from kb to b. |
| 154 | [`conv-data-kb-to-gb`](tools/conv-data-kb-to-gb/) | Convert data size from kb to gb. |
| 155 | [`conv-data-kb-to-gib`](tools/conv-data-kb-to-gib/) | Convert data size from kb to gib. |
| 156 | [`conv-data-kb-to-kib`](tools/conv-data-kb-to-kib/) | Convert data size from kb to kib. |
| 157 | [`conv-data-kb-to-mb`](tools/conv-data-kb-to-mb/) | Convert data size from kb to mb. |
| 158 | [`conv-data-kb-to-mib`](tools/conv-data-kb-to-mib/) | Convert data size from kb to mib. |
| 159 | [`conv-data-kb-to-tb`](tools/conv-data-kb-to-tb/) | Convert data size from kb to tb. |
| 160 | [`conv-data-kb-to-tib`](tools/conv-data-kb-to-tib/) | Convert data size from kb to tib. |
| 161 | [`conv-data-kib-to-b`](tools/conv-data-kib-to-b/) | Convert data size from kib to b. |
| 162 | [`conv-data-kib-to-gb`](tools/conv-data-kib-to-gb/) | Convert data size from kib to gb. |
| 163 | [`conv-data-kib-to-gib`](tools/conv-data-kib-to-gib/) | Convert data size from kib to gib. |
| 164 | [`conv-data-kib-to-kb`](tools/conv-data-kib-to-kb/) | Convert data size from kib to kb. |
| 165 | [`conv-data-kib-to-mb`](tools/conv-data-kib-to-mb/) | Convert data size from kib to mb. |
| 166 | [`conv-data-kib-to-mib`](tools/conv-data-kib-to-mib/) | Convert data size from kib to mib. |
| 167 | [`conv-data-kib-to-tb`](tools/conv-data-kib-to-tb/) | Convert data size from kib to tb. |
| 168 | [`conv-data-kib-to-tib`](tools/conv-data-kib-to-tib/) | Convert data size from kib to tib. |
| 169 | [`conv-data-mb-to-b`](tools/conv-data-mb-to-b/) | Convert data size from mb to b. |
| 170 | [`conv-data-mb-to-gb`](tools/conv-data-mb-to-gb/) | Convert data size from mb to gb. |
| 171 | [`conv-data-mb-to-gib`](tools/conv-data-mb-to-gib/) | Convert data size from mb to gib. |
| 172 | [`conv-data-mb-to-kb`](tools/conv-data-mb-to-kb/) | Convert data size from mb to kb. |
| 173 | [`conv-data-mb-to-kib`](tools/conv-data-mb-to-kib/) | Convert data size from mb to kib. |
| 174 | [`conv-data-mb-to-mib`](tools/conv-data-mb-to-mib/) | Convert data size from mb to mib. |
| 175 | [`conv-data-mb-to-tb`](tools/conv-data-mb-to-tb/) | Convert data size from mb to tb. |
| 176 | [`conv-data-mb-to-tib`](tools/conv-data-mb-to-tib/) | Convert data size from mb to tib. |
| 177 | [`conv-data-mib-to-b`](tools/conv-data-mib-to-b/) | Convert data size from mib to b. |
| 178 | [`conv-data-mib-to-gb`](tools/conv-data-mib-to-gb/) | Convert data size from mib to gb. |
| 179 | [`conv-data-mib-to-gib`](tools/conv-data-mib-to-gib/) | Convert data size from mib to gib. |
| 180 | [`conv-data-mib-to-kb`](tools/conv-data-mib-to-kb/) | Convert data size from mib to kb. |
| 181 | [`conv-data-mib-to-kib`](tools/conv-data-mib-to-kib/) | Convert data size from mib to kib. |
| 182 | [`conv-data-mib-to-mb`](tools/conv-data-mib-to-mb/) | Convert data size from mib to mb. |
| 183 | [`conv-data-mib-to-tb`](tools/conv-data-mib-to-tb/) | Convert data size from mib to tb. |
| 184 | [`conv-data-mib-to-tib`](tools/conv-data-mib-to-tib/) | Convert data size from mib to tib. |
| 185 | [`conv-data-tb-to-b`](tools/conv-data-tb-to-b/) | Convert data size from tb to b. |
| 186 | [`conv-data-tb-to-gb`](tools/conv-data-tb-to-gb/) | Convert data size from tb to gb. |
| 187 | [`conv-data-tb-to-gib`](tools/conv-data-tb-to-gib/) | Convert data size from tb to gib. |
| 188 | [`conv-data-tb-to-kb`](tools/conv-data-tb-to-kb/) | Convert data size from tb to kb. |
| 189 | [`conv-data-tb-to-kib`](tools/conv-data-tb-to-kib/) | Convert data size from tb to kib. |
| 190 | [`conv-data-tb-to-mb`](tools/conv-data-tb-to-mb/) | Convert data size from tb to mb. |
| 191 | [`conv-data-tb-to-mib`](tools/conv-data-tb-to-mib/) | Convert data size from tb to mib. |
| 192 | [`conv-data-tb-to-tib`](tools/conv-data-tb-to-tib/) | Convert data size from tb to tib. |
| 193 | [`conv-data-tib-to-b`](tools/conv-data-tib-to-b/) | Convert data size from tib to b. |
| 194 | [`conv-data-tib-to-gb`](tools/conv-data-tib-to-gb/) | Convert data size from tib to gb. |
| 195 | [`conv-data-tib-to-gib`](tools/conv-data-tib-to-gib/) | Convert data size from tib to gib. |
| 196 | [`conv-data-tib-to-kb`](tools/conv-data-tib-to-kb/) | Convert data size from tib to kb. |
| 197 | [`conv-data-tib-to-kib`](tools/conv-data-tib-to-kib/) | Convert data size from tib to kib. |
| 198 | [`conv-data-tib-to-mb`](tools/conv-data-tib-to-mb/) | Convert data size from tib to mb. |
| 199 | [`conv-data-tib-to-mib`](tools/conv-data-tib-to-mib/) | Convert data size from tib to mib. |
| 200 | [`conv-data-tib-to-tb`](tools/conv-data-tib-to-tb/) | Convert data size from tib to tb. |
| 201 | [`conv-dens-gcm3-to-kgl`](tools/conv-dens-gcm3-to-kgl/) | Convert density from gcm3 to kgL. |
| 202 | [`conv-dens-gcm3-to-kgm3`](tools/conv-dens-gcm3-to-kgm3/) | Convert density from gcm3 to kgm3. |
| 203 | [`conv-dens-gcm3-to-lbft3`](tools/conv-dens-gcm3-to-lbft3/) | Convert density from gcm3 to lbft3. |
| 204 | [`conv-dens-gcm3-to-lbgal`](tools/conv-dens-gcm3-to-lbgal/) | Convert density from gcm3 to lbgal. |
| 205 | [`conv-dens-kgl-to-gcm3`](tools/conv-dens-kgl-to-gcm3/) | Convert density from kgL to gcm3. |
| 206 | [`conv-dens-kgl-to-kgm3`](tools/conv-dens-kgl-to-kgm3/) | Convert density from kgL to kgm3. |
| 207 | [`conv-dens-kgl-to-lbft3`](tools/conv-dens-kgl-to-lbft3/) | Convert density from kgL to lbft3. |
| 208 | [`conv-dens-kgl-to-lbgal`](tools/conv-dens-kgl-to-lbgal/) | Convert density from kgL to lbgal. |
| 209 | [`conv-dens-kgm3-to-gcm3`](tools/conv-dens-kgm3-to-gcm3/) | Convert density from kgm3 to gcm3. |
| 210 | [`conv-dens-kgm3-to-kgl`](tools/conv-dens-kgm3-to-kgl/) | Convert density from kgm3 to kgL. |
| 211 | [`conv-dens-kgm3-to-lbft3`](tools/conv-dens-kgm3-to-lbft3/) | Convert density from kgm3 to lbft3. |
| 212 | [`conv-dens-kgm3-to-lbgal`](tools/conv-dens-kgm3-to-lbgal/) | Convert density from kgm3 to lbgal. |
| 213 | [`conv-dens-lbft3-to-gcm3`](tools/conv-dens-lbft3-to-gcm3/) | Convert density from lbft3 to gcm3. |
| 214 | [`conv-dens-lbft3-to-kgl`](tools/conv-dens-lbft3-to-kgl/) | Convert density from lbft3 to kgL. |
| 215 | [`conv-dens-lbft3-to-kgm3`](tools/conv-dens-lbft3-to-kgm3/) | Convert density from lbft3 to kgm3. |
| 216 | [`conv-dens-lbft3-to-lbgal`](tools/conv-dens-lbft3-to-lbgal/) | Convert density from lbft3 to lbgal. |
| 217 | [`conv-dens-lbgal-to-gcm3`](tools/conv-dens-lbgal-to-gcm3/) | Convert density from lbgal to gcm3. |
| 218 | [`conv-dens-lbgal-to-kgl`](tools/conv-dens-lbgal-to-kgl/) | Convert density from lbgal to kgL. |
| 219 | [`conv-dens-lbgal-to-kgm3`](tools/conv-dens-lbgal-to-kgm3/) | Convert density from lbgal to kgm3. |
| 220 | [`conv-dens-lbgal-to-lbft3`](tools/conv-dens-lbgal-to-lbft3/) | Convert density from lbgal to lbft3. |
| 221 | [`conv-energy-btu-to-cal`](tools/conv-energy-btu-to-cal/) | Convert energy from btu to cal. |
| 222 | [`conv-energy-btu-to-j`](tools/conv-energy-btu-to-j/) | Convert energy from btu to j. |
| 223 | [`conv-energy-btu-to-kcal`](tools/conv-energy-btu-to-kcal/) | Convert energy from btu to kcal. |
| 224 | [`conv-energy-btu-to-kj`](tools/conv-energy-btu-to-kj/) | Convert energy from btu to kj. |
| 225 | [`conv-energy-btu-to-kwh`](tools/conv-energy-btu-to-kwh/) | Convert energy from btu to kwh. |
| 226 | [`conv-energy-btu-to-mj`](tools/conv-energy-btu-to-mj/) | Convert energy from btu to mj. |
| 227 | [`conv-energy-btu-to-wh`](tools/conv-energy-btu-to-wh/) | Convert energy from btu to wh. |
| 228 | [`conv-energy-cal-to-btu`](tools/conv-energy-cal-to-btu/) | Convert energy from cal to btu. |
| 229 | [`conv-energy-cal-to-j`](tools/conv-energy-cal-to-j/) | Convert energy from cal to j. |
| 230 | [`conv-energy-cal-to-kcal`](tools/conv-energy-cal-to-kcal/) | Convert energy from cal to kcal. |
| 231 | [`conv-energy-cal-to-kj`](tools/conv-energy-cal-to-kj/) | Convert energy from cal to kj. |
| 232 | [`conv-energy-cal-to-kwh`](tools/conv-energy-cal-to-kwh/) | Convert energy from cal to kwh. |
| 233 | [`conv-energy-cal-to-mj`](tools/conv-energy-cal-to-mj/) | Convert energy from cal to mj. |
| 234 | [`conv-energy-cal-to-wh`](tools/conv-energy-cal-to-wh/) | Convert energy from cal to wh. |
| 235 | [`conv-energy-j-to-btu`](tools/conv-energy-j-to-btu/) | Convert energy from j to btu. |
| 236 | [`conv-energy-j-to-cal`](tools/conv-energy-j-to-cal/) | Convert energy from j to cal. |
| 237 | [`conv-energy-j-to-kcal`](tools/conv-energy-j-to-kcal/) | Convert energy from j to kcal. |
| 238 | [`conv-energy-j-to-kj`](tools/conv-energy-j-to-kj/) | Convert energy from j to kj. |
| 239 | [`conv-energy-j-to-kwh`](tools/conv-energy-j-to-kwh/) | Convert energy from j to kwh. |
| 240 | [`conv-energy-j-to-mj`](tools/conv-energy-j-to-mj/) | Convert energy from j to mj. |
| 241 | [`conv-energy-j-to-wh`](tools/conv-energy-j-to-wh/) | Convert energy from j to wh. |
| 242 | [`conv-energy-kcal-to-btu`](tools/conv-energy-kcal-to-btu/) | Convert energy from kcal to btu. |
| 243 | [`conv-energy-kcal-to-cal`](tools/conv-energy-kcal-to-cal/) | Convert energy from kcal to cal. |
| 244 | [`conv-energy-kcal-to-j`](tools/conv-energy-kcal-to-j/) | Convert energy from kcal to j. |
| 245 | [`conv-energy-kcal-to-kj`](tools/conv-energy-kcal-to-kj/) | Convert energy from kcal to kj. |
| 246 | [`conv-energy-kcal-to-kwh`](tools/conv-energy-kcal-to-kwh/) | Convert energy from kcal to kwh. |
| 247 | [`conv-energy-kcal-to-mj`](tools/conv-energy-kcal-to-mj/) | Convert energy from kcal to mj. |
| 248 | [`conv-energy-kcal-to-wh`](tools/conv-energy-kcal-to-wh/) | Convert energy from kcal to wh. |
| 249 | [`conv-energy-kj-to-btu`](tools/conv-energy-kj-to-btu/) | Convert energy from kj to btu. |
| 250 | [`conv-energy-kj-to-cal`](tools/conv-energy-kj-to-cal/) | Convert energy from kj to cal. |
| 251 | [`conv-energy-kj-to-j`](tools/conv-energy-kj-to-j/) | Convert energy from kj to j. |
| 252 | [`conv-energy-kj-to-kcal`](tools/conv-energy-kj-to-kcal/) | Convert energy from kj to kcal. |
| 253 | [`conv-energy-kj-to-kwh`](tools/conv-energy-kj-to-kwh/) | Convert energy from kj to kwh. |
| 254 | [`conv-energy-kj-to-mj`](tools/conv-energy-kj-to-mj/) | Convert energy from kj to mj. |
| 255 | [`conv-energy-kj-to-wh`](tools/conv-energy-kj-to-wh/) | Convert energy from kj to wh. |
| 256 | [`conv-energy-kwh-to-btu`](tools/conv-energy-kwh-to-btu/) | Convert energy from kwh to btu. |
| 257 | [`conv-energy-kwh-to-cal`](tools/conv-energy-kwh-to-cal/) | Convert energy from kwh to cal. |
| 258 | [`conv-energy-kwh-to-j`](tools/conv-energy-kwh-to-j/) | Convert energy from kwh to j. |
| 259 | [`conv-energy-kwh-to-kcal`](tools/conv-energy-kwh-to-kcal/) | Convert energy from kwh to kcal. |
| 260 | [`conv-energy-kwh-to-kj`](tools/conv-energy-kwh-to-kj/) | Convert energy from kwh to kj. |
| 261 | [`conv-energy-kwh-to-mj`](tools/conv-energy-kwh-to-mj/) | Convert energy from kwh to mj. |
| 262 | [`conv-energy-kwh-to-wh`](tools/conv-energy-kwh-to-wh/) | Convert energy from kwh to wh. |
| 263 | [`conv-energy-mj-to-btu`](tools/conv-energy-mj-to-btu/) | Convert energy from mj to btu. |
| 264 | [`conv-energy-mj-to-cal`](tools/conv-energy-mj-to-cal/) | Convert energy from mj to cal. |
| 265 | [`conv-energy-mj-to-j`](tools/conv-energy-mj-to-j/) | Convert energy from mj to j. |
| 266 | [`conv-energy-mj-to-kcal`](tools/conv-energy-mj-to-kcal/) | Convert energy from mj to kcal. |
| 267 | [`conv-energy-mj-to-kj`](tools/conv-energy-mj-to-kj/) | Convert energy from mj to kj. |
| 268 | [`conv-energy-mj-to-kwh`](tools/conv-energy-mj-to-kwh/) | Convert energy from mj to kwh. |
| 269 | [`conv-energy-mj-to-wh`](tools/conv-energy-mj-to-wh/) | Convert energy from mj to wh. |
| 270 | [`conv-energy-wh-to-btu`](tools/conv-energy-wh-to-btu/) | Convert energy from wh to btu. |
| 271 | [`conv-energy-wh-to-cal`](tools/conv-energy-wh-to-cal/) | Convert energy from wh to cal. |
| 272 | [`conv-energy-wh-to-j`](tools/conv-energy-wh-to-j/) | Convert energy from wh to j. |
| 273 | [`conv-energy-wh-to-kcal`](tools/conv-energy-wh-to-kcal/) | Convert energy from wh to kcal. |
| 274 | [`conv-energy-wh-to-kj`](tools/conv-energy-wh-to-kj/) | Convert energy from wh to kj. |
| 275 | [`conv-energy-wh-to-kwh`](tools/conv-energy-wh-to-kwh/) | Convert energy from wh to kwh. |
| 276 | [`conv-energy-wh-to-mj`](tools/conv-energy-wh-to-mj/) | Convert energy from wh to mj. |
| 277 | [`conv-force-dyn-to-kgf`](tools/conv-force-dyn-to-kgf/) | Convert force from dyn to kgf. |
| 278 | [`conv-force-dyn-to-kn`](tools/conv-force-dyn-to-kn/) | Convert force from dyn to kn. |
| 279 | [`conv-force-dyn-to-lbf`](tools/conv-force-dyn-to-lbf/) | Convert force from dyn to lbf. |
| 280 | [`conv-force-dyn-to-n`](tools/conv-force-dyn-to-n/) | Convert force from dyn to n. |
| 281 | [`conv-force-kgf-to-dyn`](tools/conv-force-kgf-to-dyn/) | Convert force from kgf to dyn. |
| 282 | [`conv-force-kgf-to-kn`](tools/conv-force-kgf-to-kn/) | Convert force from kgf to kn. |
| 283 | [`conv-force-kgf-to-lbf`](tools/conv-force-kgf-to-lbf/) | Convert force from kgf to lbf. |
| 284 | [`conv-force-kgf-to-n`](tools/conv-force-kgf-to-n/) | Convert force from kgf to n. |
| 285 | [`conv-force-kn-to-dyn`](tools/conv-force-kn-to-dyn/) | Convert force from kn to dyn. |
| 286 | [`conv-force-kn-to-kgf`](tools/conv-force-kn-to-kgf/) | Convert force from kn to kgf. |
| 287 | [`conv-force-kn-to-lbf`](tools/conv-force-kn-to-lbf/) | Convert force from kn to lbf. |
| 288 | [`conv-force-kn-to-n`](tools/conv-force-kn-to-n/) | Convert force from kn to n. |
| 289 | [`conv-force-lbf-to-dyn`](tools/conv-force-lbf-to-dyn/) | Convert force from lbf to dyn. |
| 290 | [`conv-force-lbf-to-kgf`](tools/conv-force-lbf-to-kgf/) | Convert force from lbf to kgf. |
| 291 | [`conv-force-lbf-to-kn`](tools/conv-force-lbf-to-kn/) | Convert force from lbf to kn. |
| 292 | [`conv-force-lbf-to-n`](tools/conv-force-lbf-to-n/) | Convert force from lbf to n. |
| 293 | [`conv-force-n-to-dyn`](tools/conv-force-n-to-dyn/) | Convert force from n to dyn. |
| 294 | [`conv-force-n-to-kgf`](tools/conv-force-n-to-kgf/) | Convert force from n to kgf. |
| 295 | [`conv-force-n-to-kn`](tools/conv-force-n-to-kn/) | Convert force from n to kn. |
| 296 | [`conv-force-n-to-lbf`](tools/conv-force-n-to-lbf/) | Convert force from n to lbf. |
| 297 | [`conv-freq-ghz-to-hz`](tools/conv-freq-ghz-to-hz/) | Convert frequency from ghz to hz. |
| 298 | [`conv-freq-ghz-to-khz`](tools/conv-freq-ghz-to-khz/) | Convert frequency from ghz to khz. |
| 299 | [`conv-freq-ghz-to-mhz`](tools/conv-freq-ghz-to-mhz/) | Convert frequency from ghz to mhz. |
| 300 | [`conv-freq-ghz-to-rpm`](tools/conv-freq-ghz-to-rpm/) | Convert frequency from ghz to rpm. |
| 301 | [`conv-freq-hz-to-ghz`](tools/conv-freq-hz-to-ghz/) | Convert frequency from hz to ghz. |
| 302 | [`conv-freq-hz-to-khz`](tools/conv-freq-hz-to-khz/) | Convert frequency from hz to khz. |
| 303 | [`conv-freq-hz-to-mhz`](tools/conv-freq-hz-to-mhz/) | Convert frequency from hz to mhz. |
| 304 | [`conv-freq-hz-to-rpm`](tools/conv-freq-hz-to-rpm/) | Convert frequency from hz to rpm. |
| 305 | [`conv-freq-khz-to-ghz`](tools/conv-freq-khz-to-ghz/) | Convert frequency from khz to ghz. |
| 306 | [`conv-freq-khz-to-hz`](tools/conv-freq-khz-to-hz/) | Convert frequency from khz to hz. |
| 307 | [`conv-freq-khz-to-mhz`](tools/conv-freq-khz-to-mhz/) | Convert frequency from khz to mhz. |
| 308 | [`conv-freq-khz-to-rpm`](tools/conv-freq-khz-to-rpm/) | Convert frequency from khz to rpm. |
| 309 | [`conv-freq-mhz-to-ghz`](tools/conv-freq-mhz-to-ghz/) | Convert frequency from mhz to ghz. |
| 310 | [`conv-freq-mhz-to-hz`](tools/conv-freq-mhz-to-hz/) | Convert frequency from mhz to hz. |
| 311 | [`conv-freq-mhz-to-khz`](tools/conv-freq-mhz-to-khz/) | Convert frequency from mhz to khz. |
| 312 | [`conv-freq-mhz-to-rpm`](tools/conv-freq-mhz-to-rpm/) | Convert frequency from mhz to rpm. |
| 313 | [`conv-freq-rpm-to-ghz`](tools/conv-freq-rpm-to-ghz/) | Convert frequency from rpm to ghz. |
| 314 | [`conv-freq-rpm-to-hz`](tools/conv-freq-rpm-to-hz/) | Convert frequency from rpm to hz. |
| 315 | [`conv-freq-rpm-to-khz`](tools/conv-freq-rpm-to-khz/) | Convert frequency from rpm to khz. |
| 316 | [`conv-freq-rpm-to-mhz`](tools/conv-freq-rpm-to-mhz/) | Convert frequency from rpm to mhz. |
| 317 | [`conv-illum-fc-to-lux`](tools/conv-illum-fc-to-lux/) | Convert illuminance from fc to lux. |
| 318 | [`conv-illum-fc-to-nox`](tools/conv-illum-fc-to-nox/) | Convert illuminance from fc to nox. |
| 319 | [`conv-illum-fc-to-phot`](tools/conv-illum-fc-to-phot/) | Convert illuminance from fc to phot. |
| 320 | [`conv-illum-lux-to-fc`](tools/conv-illum-lux-to-fc/) | Convert illuminance from lux to fc. |
| 321 | [`conv-illum-lux-to-nox`](tools/conv-illum-lux-to-nox/) | Convert illuminance from lux to nox. |
| 322 | [`conv-illum-lux-to-phot`](tools/conv-illum-lux-to-phot/) | Convert illuminance from lux to phot. |
| 323 | [`conv-illum-nox-to-fc`](tools/conv-illum-nox-to-fc/) | Convert illuminance from nox to fc. |
| 324 | [`conv-illum-nox-to-lux`](tools/conv-illum-nox-to-lux/) | Convert illuminance from nox to lux. |
| 325 | [`conv-illum-nox-to-phot`](tools/conv-illum-nox-to-phot/) | Convert illuminance from nox to phot. |
| 326 | [`conv-illum-phot-to-fc`](tools/conv-illum-phot-to-fc/) | Convert illuminance from phot to fc. |
| 327 | [`conv-illum-phot-to-lux`](tools/conv-illum-phot-to-lux/) | Convert illuminance from phot to lux. |
| 328 | [`conv-illum-phot-to-nox`](tools/conv-illum-phot-to-nox/) | Convert illuminance from phot to nox. |
| 329 | [`conv-len-cm-to-ft`](tools/conv-len-cm-to-ft/) | Convert length from cm to ft. |
| 330 | [`conv-len-cm-to-inch`](tools/conv-len-cm-to-inch/) | Convert length from cm to inch. |
| 331 | [`conv-len-cm-to-km`](tools/conv-len-cm-to-km/) | Convert length from cm to km. |
| 332 | [`conv-len-cm-to-m`](tools/conv-len-cm-to-m/) | Convert length from cm to m. |
| 333 | [`conv-len-cm-to-mi`](tools/conv-len-cm-to-mi/) | Convert length from cm to mi. |
| 334 | [`conv-len-cm-to-mm`](tools/conv-len-cm-to-mm/) | Convert length from cm to mm. |
| 335 | [`conv-len-cm-to-nmi`](tools/conv-len-cm-to-nmi/) | Convert length from cm to nmi. |
| 336 | [`conv-len-cm-to-yd`](tools/conv-len-cm-to-yd/) | Convert length from cm to yd. |
| 337 | [`conv-len-ft-to-cm`](tools/conv-len-ft-to-cm/) | Convert length from ft to cm. |
| 338 | [`conv-len-ft-to-inch`](tools/conv-len-ft-to-inch/) | Convert length from ft to inch. |
| 339 | [`conv-len-ft-to-km`](tools/conv-len-ft-to-km/) | Convert length from ft to km. |
| 340 | [`conv-len-ft-to-m`](tools/conv-len-ft-to-m/) | Convert length from ft to m. |
| 341 | [`conv-len-ft-to-mi`](tools/conv-len-ft-to-mi/) | Convert length from ft to mi. |
| 342 | [`conv-len-ft-to-mm`](tools/conv-len-ft-to-mm/) | Convert length from ft to mm. |
| 343 | [`conv-len-ft-to-nmi`](tools/conv-len-ft-to-nmi/) | Convert length from ft to nmi. |
| 344 | [`conv-len-ft-to-yd`](tools/conv-len-ft-to-yd/) | Convert length from ft to yd. |
| 345 | [`conv-len-inch-to-cm`](tools/conv-len-inch-to-cm/) | Convert length from inch to cm. |
| 346 | [`conv-len-inch-to-ft`](tools/conv-len-inch-to-ft/) | Convert length from inch to ft. |
| 347 | [`conv-len-inch-to-km`](tools/conv-len-inch-to-km/) | Convert length from inch to km. |
| 348 | [`conv-len-inch-to-m`](tools/conv-len-inch-to-m/) | Convert length from inch to m. |
| 349 | [`conv-len-inch-to-mi`](tools/conv-len-inch-to-mi/) | Convert length from inch to mi. |
| 350 | [`conv-len-inch-to-mm`](tools/conv-len-inch-to-mm/) | Convert length from inch to mm. |
| 351 | [`conv-len-inch-to-nmi`](tools/conv-len-inch-to-nmi/) | Convert length from inch to nmi. |
| 352 | [`conv-len-inch-to-yd`](tools/conv-len-inch-to-yd/) | Convert length from inch to yd. |
| 353 | [`conv-len-km-to-cm`](tools/conv-len-km-to-cm/) | Convert length from km to cm. |
| 354 | [`conv-len-km-to-ft`](tools/conv-len-km-to-ft/) | Convert length from km to ft. |
| 355 | [`conv-len-km-to-inch`](tools/conv-len-km-to-inch/) | Convert length from km to inch. |
| 356 | [`conv-len-km-to-m`](tools/conv-len-km-to-m/) | Convert length from km to m. |
| 357 | [`conv-len-km-to-mi`](tools/conv-len-km-to-mi/) | Convert length from km to mi. |
| 358 | [`conv-len-km-to-mm`](tools/conv-len-km-to-mm/) | Convert length from km to mm. |
| 359 | [`conv-len-km-to-nmi`](tools/conv-len-km-to-nmi/) | Convert length from km to nmi. |
| 360 | [`conv-len-km-to-yd`](tools/conv-len-km-to-yd/) | Convert length from km to yd. |
| 361 | [`conv-len-m-to-cm`](tools/conv-len-m-to-cm/) | Convert length from m to cm. |
| 362 | [`conv-len-m-to-ft`](tools/conv-len-m-to-ft/) | Convert length from m to ft. |
| 363 | [`conv-len-m-to-inch`](tools/conv-len-m-to-inch/) | Convert length from m to inch. |
| 364 | [`conv-len-m-to-km`](tools/conv-len-m-to-km/) | Convert length from m to km. |
| 365 | [`conv-len-m-to-mi`](tools/conv-len-m-to-mi/) | Convert length from m to mi. |
| 366 | [`conv-len-m-to-mm`](tools/conv-len-m-to-mm/) | Convert length from m to mm. |
| 367 | [`conv-len-m-to-nmi`](tools/conv-len-m-to-nmi/) | Convert length from m to nmi. |
| 368 | [`conv-len-m-to-yd`](tools/conv-len-m-to-yd/) | Convert length from m to yd. |
| 369 | [`conv-len-mi-to-cm`](tools/conv-len-mi-to-cm/) | Convert length from mi to cm. |
| 370 | [`conv-len-mi-to-ft`](tools/conv-len-mi-to-ft/) | Convert length from mi to ft. |
| 371 | [`conv-len-mi-to-inch`](tools/conv-len-mi-to-inch/) | Convert length from mi to inch. |
| 372 | [`conv-len-mi-to-km`](tools/conv-len-mi-to-km/) | Convert length from mi to km. |
| 373 | [`conv-len-mi-to-m`](tools/conv-len-mi-to-m/) | Convert length from mi to m. |
| 374 | [`conv-len-mi-to-mm`](tools/conv-len-mi-to-mm/) | Convert length from mi to mm. |
| 375 | [`conv-len-mi-to-nmi`](tools/conv-len-mi-to-nmi/) | Convert length from mi to nmi. |
| 376 | [`conv-len-mi-to-yd`](tools/conv-len-mi-to-yd/) | Convert length from mi to yd. |
| 377 | [`conv-len-mm-to-cm`](tools/conv-len-mm-to-cm/) | Convert length from mm to cm. |
| 378 | [`conv-len-mm-to-ft`](tools/conv-len-mm-to-ft/) | Convert length from mm to ft. |
| 379 | [`conv-len-mm-to-inch`](tools/conv-len-mm-to-inch/) | Convert length from mm to inch. |
| 380 | [`conv-len-mm-to-km`](tools/conv-len-mm-to-km/) | Convert length from mm to km. |
| 381 | [`conv-len-mm-to-m`](tools/conv-len-mm-to-m/) | Convert length from mm to m. |
| 382 | [`conv-len-mm-to-mi`](tools/conv-len-mm-to-mi/) | Convert length from mm to mi. |
| 383 | [`conv-len-mm-to-nmi`](tools/conv-len-mm-to-nmi/) | Convert length from mm to nmi. |
| 384 | [`conv-len-mm-to-yd`](tools/conv-len-mm-to-yd/) | Convert length from mm to yd. |
| 385 | [`conv-len-nmi-to-cm`](tools/conv-len-nmi-to-cm/) | Convert length from nmi to cm. |
| 386 | [`conv-len-nmi-to-ft`](tools/conv-len-nmi-to-ft/) | Convert length from nmi to ft. |
| 387 | [`conv-len-nmi-to-inch`](tools/conv-len-nmi-to-inch/) | Convert length from nmi to inch. |
| 388 | [`conv-len-nmi-to-km`](tools/conv-len-nmi-to-km/) | Convert length from nmi to km. |
| 389 | [`conv-len-nmi-to-m`](tools/conv-len-nmi-to-m/) | Convert length from nmi to m. |
| 390 | [`conv-len-nmi-to-mi`](tools/conv-len-nmi-to-mi/) | Convert length from nmi to mi. |
| 391 | [`conv-len-nmi-to-mm`](tools/conv-len-nmi-to-mm/) | Convert length from nmi to mm. |
| 392 | [`conv-len-nmi-to-yd`](tools/conv-len-nmi-to-yd/) | Convert length from nmi to yd. |
| 393 | [`conv-len-yd-to-cm`](tools/conv-len-yd-to-cm/) | Convert length from yd to cm. |
| 394 | [`conv-len-yd-to-ft`](tools/conv-len-yd-to-ft/) | Convert length from yd to ft. |
| 395 | [`conv-len-yd-to-inch`](tools/conv-len-yd-to-inch/) | Convert length from yd to inch. |
| 396 | [`conv-len-yd-to-km`](tools/conv-len-yd-to-km/) | Convert length from yd to km. |
| 397 | [`conv-len-yd-to-m`](tools/conv-len-yd-to-m/) | Convert length from yd to m. |
| 398 | [`conv-len-yd-to-mi`](tools/conv-len-yd-to-mi/) | Convert length from yd to mi. |
| 399 | [`conv-len-yd-to-mm`](tools/conv-len-yd-to-mm/) | Convert length from yd to mm. |
| 400 | [`conv-len-yd-to-nmi`](tools/conv-len-yd-to-nmi/) | Convert length from yd to nmi. |
| 401 | [`conv-mass-g-to-kg`](tools/conv-mass-g-to-kg/) | Convert mass from g to kg. |
| 402 | [`conv-mass-g-to-lb`](tools/conv-mass-g-to-lb/) | Convert mass from g to lb. |
| 403 | [`conv-mass-g-to-mg`](tools/conv-mass-g-to-mg/) | Convert mass from g to mg. |
| 404 | [`conv-mass-g-to-oz`](tools/conv-mass-g-to-oz/) | Convert mass from g to oz. |
| 405 | [`conv-mass-g-to-st`](tools/conv-mass-g-to-st/) | Convert mass from g to st. |
| 406 | [`conv-mass-g-to-tonne`](tools/conv-mass-g-to-tonne/) | Convert mass from g to tonne. |
| 407 | [`conv-mass-kg-to-g`](tools/conv-mass-kg-to-g/) | Convert mass from kg to g. |
| 408 | [`conv-mass-kg-to-lb`](tools/conv-mass-kg-to-lb/) | Convert mass from kg to lb. |
| 409 | [`conv-mass-kg-to-mg`](tools/conv-mass-kg-to-mg/) | Convert mass from kg to mg. |
| 410 | [`conv-mass-kg-to-oz`](tools/conv-mass-kg-to-oz/) | Convert mass from kg to oz. |
| 411 | [`conv-mass-kg-to-st`](tools/conv-mass-kg-to-st/) | Convert mass from kg to st. |
| 412 | [`conv-mass-kg-to-tonne`](tools/conv-mass-kg-to-tonne/) | Convert mass from kg to tonne. |
| 413 | [`conv-mass-lb-to-g`](tools/conv-mass-lb-to-g/) | Convert mass from lb to g. |
| 414 | [`conv-mass-lb-to-kg`](tools/conv-mass-lb-to-kg/) | Convert mass from lb to kg. |
| 415 | [`conv-mass-lb-to-mg`](tools/conv-mass-lb-to-mg/) | Convert mass from lb to mg. |
| 416 | [`conv-mass-lb-to-oz`](tools/conv-mass-lb-to-oz/) | Convert mass from lb to oz. |
| 417 | [`conv-mass-lb-to-st`](tools/conv-mass-lb-to-st/) | Convert mass from lb to st. |
| 418 | [`conv-mass-lb-to-tonne`](tools/conv-mass-lb-to-tonne/) | Convert mass from lb to tonne. |
| 419 | [`conv-mass-mg-to-g`](tools/conv-mass-mg-to-g/) | Convert mass from mg to g. |
| 420 | [`conv-mass-mg-to-kg`](tools/conv-mass-mg-to-kg/) | Convert mass from mg to kg. |
| 421 | [`conv-mass-mg-to-lb`](tools/conv-mass-mg-to-lb/) | Convert mass from mg to lb. |
| 422 | [`conv-mass-mg-to-oz`](tools/conv-mass-mg-to-oz/) | Convert mass from mg to oz. |
| 423 | [`conv-mass-mg-to-st`](tools/conv-mass-mg-to-st/) | Convert mass from mg to st. |
| 424 | [`conv-mass-mg-to-tonne`](tools/conv-mass-mg-to-tonne/) | Convert mass from mg to tonne. |
| 425 | [`conv-mass-oz-to-g`](tools/conv-mass-oz-to-g/) | Convert mass from oz to g. |
| 426 | [`conv-mass-oz-to-kg`](tools/conv-mass-oz-to-kg/) | Convert mass from oz to kg. |
| 427 | [`conv-mass-oz-to-lb`](tools/conv-mass-oz-to-lb/) | Convert mass from oz to lb. |
| 428 | [`conv-mass-oz-to-mg`](tools/conv-mass-oz-to-mg/) | Convert mass from oz to mg. |
| 429 | [`conv-mass-oz-to-st`](tools/conv-mass-oz-to-st/) | Convert mass from oz to st. |
| 430 | [`conv-mass-oz-to-tonne`](tools/conv-mass-oz-to-tonne/) | Convert mass from oz to tonne. |
| 431 | [`conv-mass-st-to-g`](tools/conv-mass-st-to-g/) | Convert mass from st to g. |
| 432 | [`conv-mass-st-to-kg`](tools/conv-mass-st-to-kg/) | Convert mass from st to kg. |
| 433 | [`conv-mass-st-to-lb`](tools/conv-mass-st-to-lb/) | Convert mass from st to lb. |
| 434 | [`conv-mass-st-to-mg`](tools/conv-mass-st-to-mg/) | Convert mass from st to mg. |
| 435 | [`conv-mass-st-to-oz`](tools/conv-mass-st-to-oz/) | Convert mass from st to oz. |
| 436 | [`conv-mass-st-to-tonne`](tools/conv-mass-st-to-tonne/) | Convert mass from st to tonne. |
| 437 | [`conv-mass-tonne-to-g`](tools/conv-mass-tonne-to-g/) | Convert mass from tonne to g. |
| 438 | [`conv-mass-tonne-to-kg`](tools/conv-mass-tonne-to-kg/) | Convert mass from tonne to kg. |
| 439 | [`conv-mass-tonne-to-lb`](tools/conv-mass-tonne-to-lb/) | Convert mass from tonne to lb. |
| 440 | [`conv-mass-tonne-to-mg`](tools/conv-mass-tonne-to-mg/) | Convert mass from tonne to mg. |
| 441 | [`conv-mass-tonne-to-oz`](tools/conv-mass-tonne-to-oz/) | Convert mass from tonne to oz. |
| 442 | [`conv-mass-tonne-to-st`](tools/conv-mass-tonne-to-st/) | Convert mass from tonne to st. |
| 443 | [`conv-power-btuh-to-hp`](tools/conv-power-btuh-to-hp/) | Convert power from btuh to hp. |
| 444 | [`conv-power-btuh-to-kw`](tools/conv-power-btuh-to-kw/) | Convert power from btuh to kw. |
| 445 | [`conv-power-btuh-to-mw`](tools/conv-power-btuh-to-mw/) | Convert power from btuh to mw. |
| 446 | [`conv-power-btuh-to-w`](tools/conv-power-btuh-to-w/) | Convert power from btuh to w. |
| 447 | [`conv-power-hp-to-btuh`](tools/conv-power-hp-to-btuh/) | Convert power from hp to btuh. |
| 448 | [`conv-power-hp-to-kw`](tools/conv-power-hp-to-kw/) | Convert power from hp to kw. |
| 449 | [`conv-power-hp-to-mw`](tools/conv-power-hp-to-mw/) | Convert power from hp to mw. |
| 450 | [`conv-power-hp-to-w`](tools/conv-power-hp-to-w/) | Convert power from hp to w. |
| 451 | [`conv-power-kw-to-btuh`](tools/conv-power-kw-to-btuh/) | Convert power from kw to btuh. |
| 452 | [`conv-power-kw-to-hp`](tools/conv-power-kw-to-hp/) | Convert power from kw to hp. |
| 453 | [`conv-power-kw-to-mw`](tools/conv-power-kw-to-mw/) | Convert power from kw to mw. |
| 454 | [`conv-power-kw-to-w`](tools/conv-power-kw-to-w/) | Convert power from kw to w. |
| 455 | [`conv-power-mw-to-btuh`](tools/conv-power-mw-to-btuh/) | Convert power from mw to btuh. |
| 456 | [`conv-power-mw-to-hp`](tools/conv-power-mw-to-hp/) | Convert power from mw to hp. |
| 457 | [`conv-power-mw-to-kw`](tools/conv-power-mw-to-kw/) | Convert power from mw to kw. |
| 458 | [`conv-power-mw-to-w`](tools/conv-power-mw-to-w/) | Convert power from mw to w. |
| 459 | [`conv-power-w-to-btuh`](tools/conv-power-w-to-btuh/) | Convert power from w to btuh. |
| 460 | [`conv-power-w-to-hp`](tools/conv-power-w-to-hp/) | Convert power from w to hp. |
| 461 | [`conv-power-w-to-kw`](tools/conv-power-w-to-kw/) | Convert power from w to kw. |
| 462 | [`conv-power-w-to-mw`](tools/conv-power-w-to-mw/) | Convert power from w to mw. |
| 463 | [`conv-press-atm-to-bar`](tools/conv-press-atm-to-bar/) | Convert pressure from atm to bar. |
| 464 | [`conv-press-atm-to-hpa`](tools/conv-press-atm-to-hpa/) | Convert pressure from atm to hpa. |
| 465 | [`conv-press-atm-to-kpa`](tools/conv-press-atm-to-kpa/) | Convert pressure from atm to kpa. |
| 466 | [`conv-press-atm-to-mpa`](tools/conv-press-atm-to-mpa/) | Convert pressure from atm to mpa. |
| 467 | [`conv-press-atm-to-pa`](tools/conv-press-atm-to-pa/) | Convert pressure from atm to pa. |
| 468 | [`conv-press-atm-to-psi`](tools/conv-press-atm-to-psi/) | Convert pressure from atm to psi. |
| 469 | [`conv-press-atm-to-torr`](tools/conv-press-atm-to-torr/) | Convert pressure from atm to torr. |
| 470 | [`conv-press-bar-to-atm`](tools/conv-press-bar-to-atm/) | Convert pressure from bar to atm. |
| 471 | [`conv-press-bar-to-hpa`](tools/conv-press-bar-to-hpa/) | Convert pressure from bar to hpa. |
| 472 | [`conv-press-bar-to-kpa`](tools/conv-press-bar-to-kpa/) | Convert pressure from bar to kpa. |
| 473 | [`conv-press-bar-to-mpa`](tools/conv-press-bar-to-mpa/) | Convert pressure from bar to mpa. |
| 474 | [`conv-press-bar-to-pa`](tools/conv-press-bar-to-pa/) | Convert pressure from bar to pa. |
| 475 | [`conv-press-bar-to-psi`](tools/conv-press-bar-to-psi/) | Convert pressure from bar to psi. |
| 476 | [`conv-press-bar-to-torr`](tools/conv-press-bar-to-torr/) | Convert pressure from bar to torr. |
| 477 | [`conv-press-hpa-to-atm`](tools/conv-press-hpa-to-atm/) | Convert pressure from hpa to atm. |
| 478 | [`conv-press-hpa-to-bar`](tools/conv-press-hpa-to-bar/) | Convert pressure from hpa to bar. |
| 479 | [`conv-press-hpa-to-kpa`](tools/conv-press-hpa-to-kpa/) | Convert pressure from hpa to kpa. |
| 480 | [`conv-press-hpa-to-mpa`](tools/conv-press-hpa-to-mpa/) | Convert pressure from hpa to mpa. |
| 481 | [`conv-press-hpa-to-pa`](tools/conv-press-hpa-to-pa/) | Convert pressure from hpa to pa. |
| 482 | [`conv-press-hpa-to-psi`](tools/conv-press-hpa-to-psi/) | Convert pressure from hpa to psi. |
| 483 | [`conv-press-hpa-to-torr`](tools/conv-press-hpa-to-torr/) | Convert pressure from hpa to torr. |
| 484 | [`conv-press-kpa-to-atm`](tools/conv-press-kpa-to-atm/) | Convert pressure from kpa to atm. |
| 485 | [`conv-press-kpa-to-bar`](tools/conv-press-kpa-to-bar/) | Convert pressure from kpa to bar. |
| 486 | [`conv-press-kpa-to-hpa`](tools/conv-press-kpa-to-hpa/) | Convert pressure from kpa to hpa. |
| 487 | [`conv-press-kpa-to-mpa`](tools/conv-press-kpa-to-mpa/) | Convert pressure from kpa to mpa. |
| 488 | [`conv-press-kpa-to-pa`](tools/conv-press-kpa-to-pa/) | Convert pressure from kpa to pa. |
| 489 | [`conv-press-kpa-to-psi`](tools/conv-press-kpa-to-psi/) | Convert pressure from kpa to psi. |
| 490 | [`conv-press-kpa-to-torr`](tools/conv-press-kpa-to-torr/) | Convert pressure from kpa to torr. |
| 491 | [`conv-press-mpa-to-atm`](tools/conv-press-mpa-to-atm/) | Convert pressure from mpa to atm. |
| 492 | [`conv-press-mpa-to-bar`](tools/conv-press-mpa-to-bar/) | Convert pressure from mpa to bar. |
| 493 | [`conv-press-mpa-to-hpa`](tools/conv-press-mpa-to-hpa/) | Convert pressure from mpa to hpa. |
| 494 | [`conv-press-mpa-to-kpa`](tools/conv-press-mpa-to-kpa/) | Convert pressure from mpa to kpa. |
| 495 | [`conv-press-mpa-to-pa`](tools/conv-press-mpa-to-pa/) | Convert pressure from mpa to pa. |
| 496 | [`conv-press-mpa-to-psi`](tools/conv-press-mpa-to-psi/) | Convert pressure from mpa to psi. |
| 497 | [`conv-press-mpa-to-torr`](tools/conv-press-mpa-to-torr/) | Convert pressure from mpa to torr. |
| 498 | [`conv-press-pa-to-atm`](tools/conv-press-pa-to-atm/) | Convert pressure from pa to atm. |
| 499 | [`conv-press-pa-to-bar`](tools/conv-press-pa-to-bar/) | Convert pressure from pa to bar. |
| 500 | [`conv-press-pa-to-hpa`](tools/conv-press-pa-to-hpa/) | Convert pressure from pa to hpa. |
| 501 | [`conv-press-pa-to-kpa`](tools/conv-press-pa-to-kpa/) | Convert pressure from pa to kpa. |
| 502 | [`conv-press-pa-to-mpa`](tools/conv-press-pa-to-mpa/) | Convert pressure from pa to mpa. |
| 503 | [`conv-press-pa-to-psi`](tools/conv-press-pa-to-psi/) | Convert pressure from pa to psi. |
| 504 | [`conv-press-pa-to-torr`](tools/conv-press-pa-to-torr/) | Convert pressure from pa to torr. |
| 505 | [`conv-press-psi-to-atm`](tools/conv-press-psi-to-atm/) | Convert pressure from psi to atm. |
| 506 | [`conv-press-psi-to-bar`](tools/conv-press-psi-to-bar/) | Convert pressure from psi to bar. |
| 507 | [`conv-press-psi-to-hpa`](tools/conv-press-psi-to-hpa/) | Convert pressure from psi to hpa. |
| 508 | [`conv-press-psi-to-kpa`](tools/conv-press-psi-to-kpa/) | Convert pressure from psi to kpa. |
| 509 | [`conv-press-psi-to-mpa`](tools/conv-press-psi-to-mpa/) | Convert pressure from psi to mpa. |
| 510 | [`conv-press-psi-to-pa`](tools/conv-press-psi-to-pa/) | Convert pressure from psi to pa. |
| 511 | [`conv-press-psi-to-torr`](tools/conv-press-psi-to-torr/) | Convert pressure from psi to torr. |
| 512 | [`conv-press-torr-to-atm`](tools/conv-press-torr-to-atm/) | Convert pressure from torr to atm. |
| 513 | [`conv-press-torr-to-bar`](tools/conv-press-torr-to-bar/) | Convert pressure from torr to bar. |
| 514 | [`conv-press-torr-to-hpa`](tools/conv-press-torr-to-hpa/) | Convert pressure from torr to hpa. |
| 515 | [`conv-press-torr-to-kpa`](tools/conv-press-torr-to-kpa/) | Convert pressure from torr to kpa. |
| 516 | [`conv-press-torr-to-mpa`](tools/conv-press-torr-to-mpa/) | Convert pressure from torr to mpa. |
| 517 | [`conv-press-torr-to-pa`](tools/conv-press-torr-to-pa/) | Convert pressure from torr to pa. |
| 518 | [`conv-press-torr-to-psi`](tools/conv-press-torr-to-psi/) | Convert pressure from torr to psi. |
| 519 | [`conv-rate-bps-to-bps`](tools/conv-rate-bps-to-bps/) | Convert data transfer rate from bps to Bps. |
| 520 | [`conv-rate-bps-to-gbps`](tools/conv-rate-bps-to-gbps/) | Convert data transfer rate from bps to gbps. |
| 521 | [`conv-rate-bps-to-kbps`](tools/conv-rate-bps-to-kbps/) | Convert data transfer rate from bps to kbps. |
| 522 | [`conv-rate-bps-to-mbps`](tools/conv-rate-bps-to-mbps/) | Convert data transfer rate from bps to mbps. |
| 523 | [`conv-rate-gbps-to-bps`](tools/conv-rate-gbps-to-bps/) | Convert data transfer rate from gbps to bps. |
| 524 | [`conv-rate-gbps-to-gbps`](tools/conv-rate-gbps-to-gbps/) | Convert data transfer rate from gbps to GBps. |
| 525 | [`conv-rate-gbps-to-kbps`](tools/conv-rate-gbps-to-kbps/) | Convert data transfer rate from gbps to kbps. |
| 526 | [`conv-rate-gbps-to-mbps`](tools/conv-rate-gbps-to-mbps/) | Convert data transfer rate from gbps to mbps. |
| 527 | [`conv-rate-kbps-to-bps`](tools/conv-rate-kbps-to-bps/) | Convert data transfer rate from kbps to bps. |
| 528 | [`conv-rate-kbps-to-gbps`](tools/conv-rate-kbps-to-gbps/) | Convert data transfer rate from kbps to gbps. |
| 529 | [`conv-rate-kbps-to-kbps`](tools/conv-rate-kbps-to-kbps/) | Convert data transfer rate from kbps to KBps. |
| 530 | [`conv-rate-kbps-to-mbps`](tools/conv-rate-kbps-to-mbps/) | Convert data transfer rate from kbps to mbps. |
| 531 | [`conv-rate-mbps-to-bps`](tools/conv-rate-mbps-to-bps/) | Convert data transfer rate from mbps to bps. |
| 532 | [`conv-rate-mbps-to-gbps`](tools/conv-rate-mbps-to-gbps/) | Convert data transfer rate from mbps to gbps. |
| 533 | [`conv-rate-mbps-to-kbps`](tools/conv-rate-mbps-to-kbps/) | Convert data transfer rate from mbps to kbps. |
| 534 | [`conv-rate-mbps-to-mbps`](tools/conv-rate-mbps-to-mbps/) | Convert data transfer rate from mbps to MBps. |
| 535 | [`conv-speed-fps-to-knot`](tools/conv-speed-fps-to-knot/) | Convert speed from fps to knot. |
| 536 | [`conv-speed-fps-to-kph`](tools/conv-speed-fps-to-kph/) | Convert speed from fps to kph. |
| 537 | [`conv-speed-fps-to-mach`](tools/conv-speed-fps-to-mach/) | Convert speed from fps to mach. |
| 538 | [`conv-speed-fps-to-mph`](tools/conv-speed-fps-to-mph/) | Convert speed from fps to mph. |
| 539 | [`conv-speed-fps-to-mps`](tools/conv-speed-fps-to-mps/) | Convert speed from fps to mps. |
| 540 | [`conv-speed-knot-to-fps`](tools/conv-speed-knot-to-fps/) | Convert speed from knot to fps. |
| 541 | [`conv-speed-knot-to-kph`](tools/conv-speed-knot-to-kph/) | Convert speed from knot to kph. |
| 542 | [`conv-speed-knot-to-mach`](tools/conv-speed-knot-to-mach/) | Convert speed from knot to mach. |
| 543 | [`conv-speed-knot-to-mph`](tools/conv-speed-knot-to-mph/) | Convert speed from knot to mph. |
| 544 | [`conv-speed-knot-to-mps`](tools/conv-speed-knot-to-mps/) | Convert speed from knot to mps. |
| 545 | [`conv-speed-kph-to-fps`](tools/conv-speed-kph-to-fps/) | Convert speed from kph to fps. |
| 546 | [`conv-speed-kph-to-knot`](tools/conv-speed-kph-to-knot/) | Convert speed from kph to knot. |
| 547 | [`conv-speed-kph-to-mach`](tools/conv-speed-kph-to-mach/) | Convert speed from kph to mach. |
| 548 | [`conv-speed-kph-to-mph`](tools/conv-speed-kph-to-mph/) | Convert speed from kph to mph. |
| 549 | [`conv-speed-kph-to-mps`](tools/conv-speed-kph-to-mps/) | Convert speed from kph to mps. |
| 550 | [`conv-speed-mach-to-fps`](tools/conv-speed-mach-to-fps/) | Convert speed from mach to fps. |
| 551 | [`conv-speed-mach-to-knot`](tools/conv-speed-mach-to-knot/) | Convert speed from mach to knot. |
| 552 | [`conv-speed-mach-to-kph`](tools/conv-speed-mach-to-kph/) | Convert speed from mach to kph. |
| 553 | [`conv-speed-mach-to-mph`](tools/conv-speed-mach-to-mph/) | Convert speed from mach to mph. |
| 554 | [`conv-speed-mach-to-mps`](tools/conv-speed-mach-to-mps/) | Convert speed from mach to mps. |
| 555 | [`conv-speed-mph-to-fps`](tools/conv-speed-mph-to-fps/) | Convert speed from mph to fps. |
| 556 | [`conv-speed-mph-to-knot`](tools/conv-speed-mph-to-knot/) | Convert speed from mph to knot. |
| 557 | [`conv-speed-mph-to-kph`](tools/conv-speed-mph-to-kph/) | Convert speed from mph to kph. |
| 558 | [`conv-speed-mph-to-mach`](tools/conv-speed-mph-to-mach/) | Convert speed from mph to mach. |
| 559 | [`conv-speed-mph-to-mps`](tools/conv-speed-mph-to-mps/) | Convert speed from mph to mps. |
| 560 | [`conv-speed-mps-to-fps`](tools/conv-speed-mps-to-fps/) | Convert speed from mps to fps. |
| 561 | [`conv-speed-mps-to-knot`](tools/conv-speed-mps-to-knot/) | Convert speed from mps to knot. |
| 562 | [`conv-speed-mps-to-kph`](tools/conv-speed-mps-to-kph/) | Convert speed from mps to kph. |
| 563 | [`conv-speed-mps-to-mach`](tools/conv-speed-mps-to-mach/) | Convert speed from mps to mach. |
| 564 | [`conv-speed-mps-to-mph`](tools/conv-speed-mps-to-mph/) | Convert speed from mps to mph. |
| 565 | [`conv-temp-c-to-f`](tools/conv-temp-c-to-f/) | Convert temperature from C to F. |
| 566 | [`conv-temp-c-to-k`](tools/conv-temp-c-to-k/) | Convert temperature from C to K. |
| 567 | [`conv-temp-c-to-r`](tools/conv-temp-c-to-r/) | Convert temperature from C to R. |
| 568 | [`conv-temp-f-to-c`](tools/conv-temp-f-to-c/) | Convert temperature from F to C. |
| 569 | [`conv-temp-f-to-k`](tools/conv-temp-f-to-k/) | Convert temperature from F to K. |
| 570 | [`conv-temp-f-to-r`](tools/conv-temp-f-to-r/) | Convert temperature from F to R. |
| 571 | [`conv-temp-k-to-c`](tools/conv-temp-k-to-c/) | Convert temperature from K to C. |
| 572 | [`conv-temp-k-to-f`](tools/conv-temp-k-to-f/) | Convert temperature from K to F. |
| 573 | [`conv-temp-k-to-r`](tools/conv-temp-k-to-r/) | Convert temperature from K to R. |
| 574 | [`conv-temp-r-to-c`](tools/conv-temp-r-to-c/) | Convert temperature from R to C. |
| 575 | [`conv-temp-r-to-f`](tools/conv-temp-r-to-f/) | Convert temperature from R to F. |
| 576 | [`conv-temp-r-to-k`](tools/conv-temp-r-to-k/) | Convert temperature from R to K. |
| 577 | [`conv-time-day-to-hr`](tools/conv-time-day-to-hr/) | Convert time from day to hr. |
| 578 | [`conv-time-day-to-min`](tools/conv-time-day-to-min/) | Convert time from day to min. |
| 579 | [`conv-time-day-to-ms`](tools/conv-time-day-to-ms/) | Convert time from day to ms. |
| 580 | [`conv-time-day-to-sec`](tools/conv-time-day-to-sec/) | Convert time from day to sec. |
| 581 | [`conv-time-day-to-wk`](tools/conv-time-day-to-wk/) | Convert time from day to wk. |
| 582 | [`conv-time-hr-to-day`](tools/conv-time-hr-to-day/) | Convert time from hr to day. |
| 583 | [`conv-time-hr-to-min`](tools/conv-time-hr-to-min/) | Convert time from hr to min. |
| 584 | [`conv-time-hr-to-ms`](tools/conv-time-hr-to-ms/) | Convert time from hr to ms. |
| 585 | [`conv-time-hr-to-sec`](tools/conv-time-hr-to-sec/) | Convert time from hr to sec. |
| 586 | [`conv-time-hr-to-wk`](tools/conv-time-hr-to-wk/) | Convert time from hr to wk. |
| 587 | [`conv-time-min-to-day`](tools/conv-time-min-to-day/) | Convert time from min to day. |
| 588 | [`conv-time-min-to-hr`](tools/conv-time-min-to-hr/) | Convert time from min to hr. |
| 589 | [`conv-time-min-to-ms`](tools/conv-time-min-to-ms/) | Convert time from min to ms. |
| 590 | [`conv-time-min-to-sec`](tools/conv-time-min-to-sec/) | Convert time from min to sec. |
| 591 | [`conv-time-min-to-wk`](tools/conv-time-min-to-wk/) | Convert time from min to wk. |
| 592 | [`conv-time-ms-to-day`](tools/conv-time-ms-to-day/) | Convert time from ms to day. |
| 593 | [`conv-time-ms-to-hr`](tools/conv-time-ms-to-hr/) | Convert time from ms to hr. |
| 594 | [`conv-time-ms-to-min`](tools/conv-time-ms-to-min/) | Convert time from ms to min. |
| 595 | [`conv-time-ms-to-sec`](tools/conv-time-ms-to-sec/) | Convert time from ms to sec. |
| 596 | [`conv-time-ms-to-wk`](tools/conv-time-ms-to-wk/) | Convert time from ms to wk. |
| 597 | [`conv-time-sec-to-day`](tools/conv-time-sec-to-day/) | Convert time from sec to day. |
| 598 | [`conv-time-sec-to-hr`](tools/conv-time-sec-to-hr/) | Convert time from sec to hr. |
| 599 | [`conv-time-sec-to-min`](tools/conv-time-sec-to-min/) | Convert time from sec to min. |
| 600 | [`conv-time-sec-to-ms`](tools/conv-time-sec-to-ms/) | Convert time from sec to ms. |
| 601 | [`conv-time-sec-to-wk`](tools/conv-time-sec-to-wk/) | Convert time from sec to wk. |
| 602 | [`conv-time-wk-to-day`](tools/conv-time-wk-to-day/) | Convert time from wk to day. |
| 603 | [`conv-time-wk-to-hr`](tools/conv-time-wk-to-hr/) | Convert time from wk to hr. |
| 604 | [`conv-time-wk-to-min`](tools/conv-time-wk-to-min/) | Convert time from wk to min. |
| 605 | [`conv-time-wk-to-ms`](tools/conv-time-wk-to-ms/) | Convert time from wk to ms. |
| 606 | [`conv-time-wk-to-sec`](tools/conv-time-wk-to-sec/) | Convert time from wk to sec. |
| 607 | [`conv-torque-ftlb-to-inlb`](tools/conv-torque-ftlb-to-inlb/) | Convert torque from ftlb to inlb. |
| 608 | [`conv-torque-ftlb-to-kgcm`](tools/conv-torque-ftlb-to-kgcm/) | Convert torque from ftlb to kgcm. |
| 609 | [`conv-torque-ftlb-to-knm`](tools/conv-torque-ftlb-to-knm/) | Convert torque from ftlb to knm. |
| 610 | [`conv-torque-ftlb-to-nm`](tools/conv-torque-ftlb-to-nm/) | Convert torque from ftlb to nm. |
| 611 | [`conv-torque-inlb-to-ftlb`](tools/conv-torque-inlb-to-ftlb/) | Convert torque from inlb to ftlb. |
| 612 | [`conv-torque-inlb-to-kgcm`](tools/conv-torque-inlb-to-kgcm/) | Convert torque from inlb to kgcm. |
| 613 | [`conv-torque-inlb-to-knm`](tools/conv-torque-inlb-to-knm/) | Convert torque from inlb to knm. |
| 614 | [`conv-torque-inlb-to-nm`](tools/conv-torque-inlb-to-nm/) | Convert torque from inlb to nm. |
| 615 | [`conv-torque-kgcm-to-ftlb`](tools/conv-torque-kgcm-to-ftlb/) | Convert torque from kgcm to ftlb. |
| 616 | [`conv-torque-kgcm-to-inlb`](tools/conv-torque-kgcm-to-inlb/) | Convert torque from kgcm to inlb. |
| 617 | [`conv-torque-kgcm-to-knm`](tools/conv-torque-kgcm-to-knm/) | Convert torque from kgcm to knm. |
| 618 | [`conv-torque-kgcm-to-nm`](tools/conv-torque-kgcm-to-nm/) | Convert torque from kgcm to nm. |
| 619 | [`conv-torque-knm-to-ftlb`](tools/conv-torque-knm-to-ftlb/) | Convert torque from knm to ftlb. |
| 620 | [`conv-torque-knm-to-inlb`](tools/conv-torque-knm-to-inlb/) | Convert torque from knm to inlb. |
| 621 | [`conv-torque-knm-to-kgcm`](tools/conv-torque-knm-to-kgcm/) | Convert torque from knm to kgcm. |
| 622 | [`conv-torque-knm-to-nm`](tools/conv-torque-knm-to-nm/) | Convert torque from knm to nm. |
| 623 | [`conv-torque-nm-to-ftlb`](tools/conv-torque-nm-to-ftlb/) | Convert torque from nm to ftlb. |
| 624 | [`conv-torque-nm-to-inlb`](tools/conv-torque-nm-to-inlb/) | Convert torque from nm to inlb. |
| 625 | [`conv-torque-nm-to-kgcm`](tools/conv-torque-nm-to-kgcm/) | Convert torque from nm to kgcm. |
| 626 | [`conv-torque-nm-to-knm`](tools/conv-torque-nm-to-knm/) | Convert torque from nm to knm. |
| 627 | [`conv-vol-cl-to-cup`](tools/conv-vol-cl-to-cup/) | Convert volume from cl to cup. |
| 628 | [`conv-vol-cl-to-floz`](tools/conv-vol-cl-to-floz/) | Convert volume from cl to floz. |
| 629 | [`conv-vol-cl-to-gal`](tools/conv-vol-cl-to-gal/) | Convert volume from cl to gal. |
| 630 | [`conv-vol-cl-to-l`](tools/conv-vol-cl-to-l/) | Convert volume from cl to l. |
| 631 | [`conv-vol-cl-to-m3`](tools/conv-vol-cl-to-m3/) | Convert volume from cl to m3. |
| 632 | [`conv-vol-cl-to-ml`](tools/conv-vol-cl-to-ml/) | Convert volume from cl to ml. |
| 633 | [`conv-vol-cl-to-pt`](tools/conv-vol-cl-to-pt/) | Convert volume from cl to pt. |
| 634 | [`conv-vol-cl-to-qt`](tools/conv-vol-cl-to-qt/) | Convert volume from cl to qt. |
| 635 | [`conv-vol-cup-to-cl`](tools/conv-vol-cup-to-cl/) | Convert volume from cup to cl. |
| 636 | [`conv-vol-cup-to-floz`](tools/conv-vol-cup-to-floz/) | Convert volume from cup to floz. |
| 637 | [`conv-vol-cup-to-gal`](tools/conv-vol-cup-to-gal/) | Convert volume from cup to gal. |
| 638 | [`conv-vol-cup-to-l`](tools/conv-vol-cup-to-l/) | Convert volume from cup to l. |
| 639 | [`conv-vol-cup-to-m3`](tools/conv-vol-cup-to-m3/) | Convert volume from cup to m3. |
| 640 | [`conv-vol-cup-to-ml`](tools/conv-vol-cup-to-ml/) | Convert volume from cup to ml. |
| 641 | [`conv-vol-cup-to-pt`](tools/conv-vol-cup-to-pt/) | Convert volume from cup to pt. |
| 642 | [`conv-vol-cup-to-qt`](tools/conv-vol-cup-to-qt/) | Convert volume from cup to qt. |
| 643 | [`conv-vol-floz-to-cl`](tools/conv-vol-floz-to-cl/) | Convert volume from floz to cl. |
| 644 | [`conv-vol-floz-to-cup`](tools/conv-vol-floz-to-cup/) | Convert volume from floz to cup. |
| 645 | [`conv-vol-floz-to-gal`](tools/conv-vol-floz-to-gal/) | Convert volume from floz to gal. |
| 646 | [`conv-vol-floz-to-l`](tools/conv-vol-floz-to-l/) | Convert volume from floz to l. |
| 647 | [`conv-vol-floz-to-m3`](tools/conv-vol-floz-to-m3/) | Convert volume from floz to m3. |
| 648 | [`conv-vol-floz-to-ml`](tools/conv-vol-floz-to-ml/) | Convert volume from floz to ml. |
| 649 | [`conv-vol-floz-to-pt`](tools/conv-vol-floz-to-pt/) | Convert volume from floz to pt. |
| 650 | [`conv-vol-floz-to-qt`](tools/conv-vol-floz-to-qt/) | Convert volume from floz to qt. |
| 651 | [`conv-vol-gal-to-cl`](tools/conv-vol-gal-to-cl/) | Convert volume from gal to cl. |
| 652 | [`conv-vol-gal-to-cup`](tools/conv-vol-gal-to-cup/) | Convert volume from gal to cup. |
| 653 | [`conv-vol-gal-to-floz`](tools/conv-vol-gal-to-floz/) | Convert volume from gal to floz. |
| 654 | [`conv-vol-gal-to-l`](tools/conv-vol-gal-to-l/) | Convert volume from gal to l. |
| 655 | [`conv-vol-gal-to-m3`](tools/conv-vol-gal-to-m3/) | Convert volume from gal to m3. |
| 656 | [`conv-vol-gal-to-ml`](tools/conv-vol-gal-to-ml/) | Convert volume from gal to ml. |
| 657 | [`conv-vol-gal-to-pt`](tools/conv-vol-gal-to-pt/) | Convert volume from gal to pt. |
| 658 | [`conv-vol-gal-to-qt`](tools/conv-vol-gal-to-qt/) | Convert volume from gal to qt. |
| 659 | [`conv-vol-l-to-cl`](tools/conv-vol-l-to-cl/) | Convert volume from l to cl. |
| 660 | [`conv-vol-l-to-cup`](tools/conv-vol-l-to-cup/) | Convert volume from l to cup. |
| 661 | [`conv-vol-l-to-floz`](tools/conv-vol-l-to-floz/) | Convert volume from l to floz. |
| 662 | [`conv-vol-l-to-gal`](tools/conv-vol-l-to-gal/) | Convert volume from l to gal. |
| 663 | [`conv-vol-l-to-m3`](tools/conv-vol-l-to-m3/) | Convert volume from l to m3. |
| 664 | [`conv-vol-l-to-ml`](tools/conv-vol-l-to-ml/) | Convert volume from l to ml. |
| 665 | [`conv-vol-l-to-pt`](tools/conv-vol-l-to-pt/) | Convert volume from l to pt. |
| 666 | [`conv-vol-l-to-qt`](tools/conv-vol-l-to-qt/) | Convert volume from l to qt. |
| 667 | [`conv-vol-m3-to-cl`](tools/conv-vol-m3-to-cl/) | Convert volume from m3 to cl. |
| 668 | [`conv-vol-m3-to-cup`](tools/conv-vol-m3-to-cup/) | Convert volume from m3 to cup. |
| 669 | [`conv-vol-m3-to-floz`](tools/conv-vol-m3-to-floz/) | Convert volume from m3 to floz. |
| 670 | [`conv-vol-m3-to-gal`](tools/conv-vol-m3-to-gal/) | Convert volume from m3 to gal. |
| 671 | [`conv-vol-m3-to-l`](tools/conv-vol-m3-to-l/) | Convert volume from m3 to l. |
| 672 | [`conv-vol-m3-to-ml`](tools/conv-vol-m3-to-ml/) | Convert volume from m3 to ml. |
| 673 | [`conv-vol-m3-to-pt`](tools/conv-vol-m3-to-pt/) | Convert volume from m3 to pt. |
| 674 | [`conv-vol-m3-to-qt`](tools/conv-vol-m3-to-qt/) | Convert volume from m3 to qt. |
| 675 | [`conv-vol-ml-to-cl`](tools/conv-vol-ml-to-cl/) | Convert volume from ml to cl. |
| 676 | [`conv-vol-ml-to-cup`](tools/conv-vol-ml-to-cup/) | Convert volume from ml to cup. |
| 677 | [`conv-vol-ml-to-floz`](tools/conv-vol-ml-to-floz/) | Convert volume from ml to floz. |
| 678 | [`conv-vol-ml-to-gal`](tools/conv-vol-ml-to-gal/) | Convert volume from ml to gal. |
| 679 | [`conv-vol-ml-to-l`](tools/conv-vol-ml-to-l/) | Convert volume from ml to l. |
| 680 | [`conv-vol-ml-to-m3`](tools/conv-vol-ml-to-m3/) | Convert volume from ml to m3. |
| 681 | [`conv-vol-ml-to-pt`](tools/conv-vol-ml-to-pt/) | Convert volume from ml to pt. |
| 682 | [`conv-vol-ml-to-qt`](tools/conv-vol-ml-to-qt/) | Convert volume from ml to qt. |
| 683 | [`conv-vol-pt-to-cl`](tools/conv-vol-pt-to-cl/) | Convert volume from pt to cl. |
| 684 | [`conv-vol-pt-to-cup`](tools/conv-vol-pt-to-cup/) | Convert volume from pt to cup. |
| 685 | [`conv-vol-pt-to-floz`](tools/conv-vol-pt-to-floz/) | Convert volume from pt to floz. |
| 686 | [`conv-vol-pt-to-gal`](tools/conv-vol-pt-to-gal/) | Convert volume from pt to gal. |
| 687 | [`conv-vol-pt-to-l`](tools/conv-vol-pt-to-l/) | Convert volume from pt to l. |
| 688 | [`conv-vol-pt-to-m3`](tools/conv-vol-pt-to-m3/) | Convert volume from pt to m3. |
| 689 | [`conv-vol-pt-to-ml`](tools/conv-vol-pt-to-ml/) | Convert volume from pt to ml. |
| 690 | [`conv-vol-pt-to-qt`](tools/conv-vol-pt-to-qt/) | Convert volume from pt to qt. |
| 691 | [`conv-vol-qt-to-cl`](tools/conv-vol-qt-to-cl/) | Convert volume from qt to cl. |
| 692 | [`conv-vol-qt-to-cup`](tools/conv-vol-qt-to-cup/) | Convert volume from qt to cup. |
| 693 | [`conv-vol-qt-to-floz`](tools/conv-vol-qt-to-floz/) | Convert volume from qt to floz. |
| 694 | [`conv-vol-qt-to-gal`](tools/conv-vol-qt-to-gal/) | Convert volume from qt to gal. |
| 695 | [`conv-vol-qt-to-l`](tools/conv-vol-qt-to-l/) | Convert volume from qt to l. |
| 696 | [`conv-vol-qt-to-m3`](tools/conv-vol-qt-to-m3/) | Convert volume from qt to m3. |
| 697 | [`conv-vol-qt-to-ml`](tools/conv-vol-qt-to-ml/) | Convert volume from qt to ml. |
| 698 | [`conv-vol-qt-to-pt`](tools/conv-vol-qt-to-pt/) | Convert volume from qt to pt. |
| 699 | [`countdown-timer`](tools/countdown-timer/) | Simple terminal countdown timer in seconds. |
| 700 | [`csv-stats`](tools/csv-stats/) | Show row/column count and missing-value statistics for a CSV file. |
| 701 | [`csv-to-json`](tools/csv-to-json/) | Convert a CSV file or stdin into formatted JSON. |
| 702 | [`cube-calc`](tools/cube-calc/) | Calculate volume, surface area, and space diagonal of a cube. |
| 703 | [`cuboid-calc`](tools/cuboid-calc/) | Calculate volume and surface area of a rectangular prism. |
| 704 | [`cylinder-calc`](tools/cylinder-calc/) | Calculate volume and surface area of a cylinder. |
| 705 | [`data-size-converter`](tools/data-size-converter/) | Convert digital storage units (B, KB, MB, GB, TB, KiB, MiB, GiB, TiB). |
| 706 | [`days-between`](tools/days-between/) | Calculate exact days, weeks, and business days between two ISO dates. |
| 707 | [`dice-roller`](tools/dice-roller/) | Roll tabletop RPG dice using standard NdM+K notation. |
| 708 | [`digest-blake2b`](tools/digest-blake2b/) | Compute the BLAKE2B hex digest of text or stdin. |
| 709 | [`digest-blake2s`](tools/digest-blake2s/) | Compute the BLAKE2S hex digest of text or stdin. |
| 710 | [`digest-md5`](tools/digest-md5/) | Compute the MD5 hex digest of text or stdin. |
| 711 | [`digest-sha1`](tools/digest-sha1/) | Compute the SHA1 hex digest of text or stdin. |
| 712 | [`digest-sha224`](tools/digest-sha224/) | Compute the SHA224 hex digest of text or stdin. |
| 713 | [`digest-sha256`](tools/digest-sha256/) | Compute the SHA256 hex digest of text or stdin. |
| 714 | [`digest-sha3-256`](tools/digest-sha3-256/) | Compute the SHA3_256 hex digest of text or stdin. |
| 715 | [`digest-sha3-512`](tools/digest-sha3-512/) | Compute the SHA3_512 hex digest of text or stdin. |
| 716 | [`digest-sha384`](tools/digest-sha384/) | Compute the SHA384 hex digest of text or stdin. |
| 717 | [`digest-sha512`](tools/digest-sha512/) | Compute the SHA512 hex digest of text or stdin. |
| 718 | [`distance-2d-3d`](tools/distance-2d-3d/) | Compute Euclidean distance between two 2D or 3D points. |
| 719 | [`div-by-10-check`](tools/div-by-10-check/) | Check whether one or more integers are divisible by 10. |
| 720 | [`div-by-11-check`](tools/div-by-11-check/) | Check whether one or more integers are divisible by 11. |
| 721 | [`div-by-12-check`](tools/div-by-12-check/) | Check whether one or more integers are divisible by 12. |
| 722 | [`div-by-13-check`](tools/div-by-13-check/) | Check whether one or more integers are divisible by 13. |
| 723 | [`div-by-15-check`](tools/div-by-15-check/) | Check whether one or more integers are divisible by 15. |
| 724 | [`div-by-16-check`](tools/div-by-16-check/) | Check whether one or more integers are divisible by 16. |
| 725 | [`div-by-17-check`](tools/div-by-17-check/) | Check whether one or more integers are divisible by 17. |
| 726 | [`div-by-19-check`](tools/div-by-19-check/) | Check whether one or more integers are divisible by 19. |
| 727 | [`div-by-3-check`](tools/div-by-3-check/) | Check whether one or more integers are divisible by 3. |
| 728 | [`div-by-4-check`](tools/div-by-4-check/) | Check whether one or more integers are divisible by 4. |
| 729 | [`div-by-5-check`](tools/div-by-5-check/) | Check whether one or more integers are divisible by 5. |
| 730 | [`div-by-6-check`](tools/div-by-6-check/) | Check whether one or more integers are divisible by 6. |
| 731 | [`div-by-7-check`](tools/div-by-7-check/) | Check whether one or more integers are divisible by 7. |
| 732 | [`div-by-8-check`](tools/div-by-8-check/) | Check whether one or more integers are divisible by 8. |
| 733 | [`div-by-9-check`](tools/div-by-9-check/) | Check whether one or more integers are divisible by 9. |
| 734 | [`dnd-stat-roller`](tools/dnd-stat-roller/) | Roll a set of 6 D&D 5e ability scores using 4d6 drop lowest. |
| 735 | [`duration-formatter`](tools/duration-formatter/) | Convert seconds into human-readable duration (d, h, m, s). |
| 736 | [`ellipse-area-calc`](tools/ellipse-area-calc/) | Calculate area and approximate perimeter of an ellipse. |
| 737 | [`energy-converter`](tools/energy-converter/) | Convert energy between J, kJ, cal, kcal, Wh, and kWh. |
| 738 | [`env-parser`](tools/env-parser/) | Parse a .env file and output key-value pairs as JSON. |
| 739 | [`extract-emails`](tools/extract-emails/) | Extract email addresses from text or stdin. |
| 740 | [`extract-floats`](tools/extract-floats/) | Extract floating-point numbers from text or stdin. |
| 741 | [`extract-hashtags`](tools/extract-hashtags/) | Extract #hashtags from text or stdin. |
| 742 | [`extract-hex-colors`](tools/extract-hex-colors/) | Extract #RRGGBB hex color codes from text or stdin. |
| 743 | [`extract-integers`](tools/extract-integers/) | Extract integer numbers from text or stdin. |
| 744 | [`extract-ipv4`](tools/extract-ipv4/) | Extract IPv4 addresses from text or stdin. |
| 745 | [`extract-iso-dates`](tools/extract-iso-dates/) | Extract YYYY-MM-DD ISO dates from text or stdin. |
| 746 | [`extract-mentions`](tools/extract-mentions/) | Extract @mentions from text or stdin. |
| 747 | [`extract-urls`](tools/extract-urls/) | Extract HTTP/HTTPS URLs from text or stdin. |
| 748 | [`extract-uuids`](tools/extract-uuids/) | Extract UUID strings from text or stdin. |
| 749 | [`factorial-comb-perm`](tools/factorial-comb-perm/) | Compute factorial, combinations nCr, and permutations nPr. |
| 750 | [`fantasy-name-gen`](tools/fantasy-name-gen/) | Generate random fantasy character names for RPG campaigns. |
| 751 | [`fibonacci-cli`](tools/fibonacci-cli/) | Generate Fibonacci numbers or get the Nth Fibonacci term. |
| 752 | [`file-tree-printer`](tools/file-tree-printer/) | Print a clean ASCII directory tree up to a specified depth. |
| 753 | [`fin-break-even`](tools/fin-break-even/) | Calculate break-even units from fixed cost, price, and unit cost. |
| 754 | [`fin-cagr-calc`](tools/fin-cagr-calc/) | Calculate Compound Annual Growth Rate (CAGR). |
| 755 | [`fin-discount-calc`](tools/fin-discount-calc/) | Calculate sale price and savings after a discount. |
| 756 | [`fin-hourly-to-salary`](tools/fin-hourly-to-salary/) | Estimate annual salary from hourly wage. |
| 757 | [`fin-pct-change`](tools/fin-pct-change/) | Calculate percentage change from old to new value. |
| 758 | [`fin-profit-margin`](tools/fin-profit-margin/) | Calculate profit, margin %, and markup %. |
| 759 | [`fin-roi-calc`](tools/fin-roi-calc/) | Calculate Return on Investment (ROI %). |
| 760 | [`fin-rule-of-72`](tools/fin-rule-of-72/) | Estimate years to double an investment using the Rule of 72. |
| 761 | [`fin-salary-to-hourly`](tools/fin-salary-to-hourly/) | Estimate hourly wage from annual salary. |
| 762 | [`fin-sales-tax`](tools/fin-sales-tax/) | Add sales tax to a subtotal price. |
| 763 | [`fin-simple-interest`](tools/fin-simple-interest/) | Calculate simple interest I = P * r * t. |
| 764 | [`fin-vat-extract`](tools/fin-vat-extract/) | Extract pre-tax amount and VAT from a VAT-inclusive price. |
| 765 | [`fraction-reducer`](tools/fraction-reducer/) | Simplify a fraction or perform exact rational arithmetic. |
| 766 | [`fuel-kml-to-mpg`](tools/fuel-kml-to-mpg/) | Convert fuel economy from km/L to mpg (US). |
| 767 | [`fuel-l100km-to-mpg`](tools/fuel-l100km-to-mpg/) | Convert fuel economy from L/100km to mpg (US). |
| 768 | [`fuel-mpg-to-kml`](tools/fuel-mpg-to-kml/) | Convert fuel economy from mpg (US) to km/L. |
| 769 | [`fuel-mpg-to-l100km`](tools/fuel-mpg-to-l100km/) | Convert fuel economy from mpg (US) to L/100km. |
| 770 | [`gcd-lcm`](tools/gcd-lcm/) | Calculate GCD and LCM for two or more integers. |
| 771 | [`hangman-cli`](tools/hangman-cli/) | Classic terminal Hangman word guessing game. |
| 772 | [`hash-tool`](tools/hash-tool/) | Compute MD5, SHA-1, SHA-256, or SHA-512 hash of text or a file. |
| 773 | [`hemisphere-calc`](tools/hemisphere-calc/) | Calculate volume and total surface area of a hemisphere. |
| 774 | [`hex-encoder`](tools/hex-encoder/) | Encode UTF-8 text to hexadecimal or decode hex back to text. |
| 775 | [`html-escaper`](tools/html-escaper/) | Escape or unescape HTML entities in text. |
| 776 | [`http-status-lookup`](tools/http-status-lookup/) | Look up standard HTTP status codes and their meanings. |
| 777 | [`ini-to-json`](tools/ini-to-json/) | Convert an INI config file into JSON. |
| 778 | [`initiative-tracker`](tools/initiative-tracker/) | Sort RPG combatants by rolled or provided initiative values. |
| 779 | [`ip-info-calc`](tools/ip-info-calc/) | Inspect an IPv4 CIDR network (network, broadcast, netmask, host count). |
| 780 | [`json-flattener`](tools/json-flattener/) | Flatten nested JSON objects into dot-separated keys. |
| 781 | [`json-pretty`](tools/json-pretty/) | Pretty-print, validate, or minify JSON from a file or stdin. |
| 782 | [`json-to-csv`](tools/json-to-csv/) | Convert a JSON array of objects to CSV output. |
| 783 | [`jwt-decoder`](tools/jwt-decoder/) | Decode header and payload of a JWT token without verifying signature. |
| 784 | [`leap-year-check`](tools/leap-year-check/) | Check whether one or more years are leap years. |
| 785 | [`length-converter`](tools/length-converter/) | Convert lengths between mm, cm, m, km, in, ft, yd, and mi. |
| 786 | [`line-sorter`](tools/line-sorter/) | Sort lines alphabetically, numerically, by length, or randomly. |
| 787 | [`linear-regression`](tools/linear-regression/) | Fit simple linear regression (y = mx + b) from x,y pairs. |
| 788 | [`loan-emi-calc`](tools/loan-emi-calc/) | Calculate monthly loan payment (EMI), total payment, and total interest. |
| 789 | [`loot-generator`](tools/loot-generator/) | Generate random RPG treasure chests and magical items. |
| 790 | [`lorem-gen`](tools/lorem-gen/) | Generate placeholder Lorem Ipsum paragraphs or sentences. |
| 791 | [`magic-8ball`](tools/magic-8ball/) | Ask a question and receive a classic Magic 8-Ball answer. |
| 792 | [`math-abs`](tools/math-abs/) | Compute the absolute value of a number. |
| 793 | [`math-cbrt`](tools/math-cbrt/) | Compute the cube root of a number. |
| 794 | [`math-cos-deg`](tools/math-cos-deg/) | Compute cos(angle) where angle is given in degrees. |
| 795 | [`math-cosh`](tools/math-cosh/) | Compute hyperbolic cosine cosh(x). |
| 796 | [`math-deg2rad`](tools/math-deg2rad/) | Convert degrees to radians. |
| 797 | [`math-exp`](tools/math-exp/) | Compute e raised to the power x. |
| 798 | [`math-floor-ceil`](tools/math-floor-ceil/) | Show floor, ceil, and rounded values for a float. |
| 799 | [`math-ln`](tools/math-ln/) | Compute the natural logarithm (ln) of a positive number. |
| 800 | [`math-log10`](tools/math-log10/) | Compute the base-10 logarithm of a positive number. |
| 801 | [`math-log2`](tools/math-log2/) | Compute the base-2 logarithm of a positive number. |
| 802 | [`math-rad2deg`](tools/math-rad2deg/) | Convert radians to degrees. |
| 803 | [`math-sin-deg`](tools/math-sin-deg/) | Compute sin(angle) where angle is given in degrees. |
| 804 | [`math-sinh`](tools/math-sinh/) | Compute hyperbolic sine sinh(x). |
| 805 | [`math-sqrt`](tools/math-sqrt/) | Compute the square root of a non-negative number. |
| 806 | [`math-tan-deg`](tools/math-tan-deg/) | Compute tan(angle) where angle is given in degrees. |
| 807 | [`math-tanh`](tools/math-tanh/) | Compute hyperbolic tangent tanh(x). |
| 808 | [`matrix-ops`](tools/matrix-ops/) | Perform basic JSON matrix operations (add, multiply, transpose). |
| 809 | [`md-table-gen`](tools/md-table-gen/) | Convert CSV input into a formatted Markdown table. |
| 810 | [`md-toc-gen`](tools/md-toc-gen/) | Generate a Markdown Table of Contents from heading lines. |
| 811 | [`modulo-calc`](tools/modulo-calc/) | Compute integer quotient and remainder for a / b. |
| 812 | [`morse-translator`](tools/morse-translator/) | Encode text to Morse code or decode Morse code back to text. |
| 813 | [`num-armstrong-check`](tools/num-armstrong-check/) | Check whether an integer is an Armstrong (narcissistic) number. |
| 814 | [`num-bin-to-dec`](tools/num-bin-to-dec/) | Convert an integer from bin (base 2) to dec (base 10). |
| 815 | [`num-bin-to-hex`](tools/num-bin-to-hex/) | Convert an integer from bin (base 2) to hex (base 16). |
| 816 | [`num-bin-to-oct`](tools/num-bin-to-oct/) | Convert an integer from bin (base 2) to oct (base 8). |
| 817 | [`num-bit-count`](tools/num-bit-count/) | Count set bits (popcount) in the binary representation of an integer. |
| 818 | [`num-catalan-seq`](tools/num-catalan-seq/) | Print the first N Catalan numbers. |
| 819 | [`num-cube-seq`](tools/num-cube-seq/) | Print the first N cube numbers. |
| 820 | [`num-dec-to-bin`](tools/num-dec-to-bin/) | Convert an integer from dec (base 10) to bin (base 2). |
| 821 | [`num-dec-to-hex`](tools/num-dec-to-hex/) | Convert an integer from dec (base 10) to hex (base 16). |
| 822 | [`num-dec-to-oct`](tools/num-dec-to-oct/) | Convert an integer from dec (base 10) to oct (base 8). |
| 823 | [`num-digit-sum`](tools/num-digit-sum/) | Compute the sum of digits of an integer. |
| 824 | [`num-digital-root`](tools/num-digital-root/) | Compute the digital root of a non-negative integer. |
| 825 | [`num-divisors`](tools/num-divisors/) | List all positive divisors of an integer. |
| 826 | [`num-even-odd`](tools/num-even-odd/) | Check whether an integer is even or odd. |
| 827 | [`num-happy-check`](tools/num-happy-check/) | Check if a positive integer is a happy number. |
| 828 | [`num-harshad-check`](tools/num-harshad-check/) | Check if a positive integer is a Harshad (Niven) number. |
| 829 | [`num-hex-to-bin`](tools/num-hex-to-bin/) | Convert an integer from hex (base 16) to bin (base 2). |
| 830 | [`num-hex-to-dec`](tools/num-hex-to-dec/) | Convert an integer from hex (base 16) to dec (base 10). |
| 831 | [`num-hex-to-oct`](tools/num-hex-to-oct/) | Convert an integer from hex (base 16) to oct (base 8). |
| 832 | [`num-hexagonal-seq`](tools/num-hexagonal-seq/) | Print the first N hexagonal numbers. |
| 833 | [`num-lucas-seq`](tools/num-lucas-seq/) | Print the first N Lucas numbers. |
| 834 | [`num-oct-to-bin`](tools/num-oct-to-bin/) | Convert an integer from oct (base 8) to bin (base 2). |
| 835 | [`num-oct-to-dec`](tools/num-oct-to-dec/) | Convert an integer from oct (base 8) to dec (base 10). |
| 836 | [`num-oct-to-hex`](tools/num-oct-to-hex/) | Convert an integer from oct (base 8) to hex (base 16). |
| 837 | [`num-pascal-row`](tools/num-pascal-row/) | Print row N of Pascal's triangle. |
| 838 | [`num-pentagonal-seq`](tools/num-pentagonal-seq/) | Print the first N pentagonal numbers. |
| 839 | [`num-perfect-check`](tools/num-perfect-check/) | Check whether a positive integer is a perfect number. |
| 840 | [`num-power-of-two`](tools/num-power-of-two/) | Check whether an integer is a power of two. |
| 841 | [`num-reverse-digits`](tools/num-reverse-digits/) | Reverse the digits of an integer. |
| 842 | [`num-square-seq`](tools/num-square-seq/) | Print the first N perfect square numbers. |
| 843 | [`num-triangle-seq`](tools/num-triangle-seq/) | Print the first N triangular numbers. |
| 844 | [`num-tribonacci-seq`](tools/num-tribonacci-seq/) | Print the first N Tribonacci numbers. |
| 845 | [`number-guess-game`](tools/number-guess-game/) | Interactive terminal number guessing game with difficulty levels. |
| 846 | [`ohms-law`](tools/ohms-law/) | Calculate voltage, current, resistance, and power using Ohm's Law. |
| 847 | [`palindrome-checker`](tools/palindrome-checker/) | Check if a word or sentence is a palindrome (ignoring punctuation and case). |
| 848 | [`pangram-checker`](tools/pangram-checker/) | Check if a sentence contains every letter of the English alphabet. |
| 849 | [`parallelogram-area-calc`](tools/parallelogram-area-calc/) | Calculate area of a parallelogram. |
| 850 | [`password-gen`](tools/password-gen/) | Generate cryptographically strong random passwords. |
| 851 | [`percent-of`](tools/percent-of/) | Calculate X percent of Y. |
| 852 | [`phys-capacitor-energy`](tools/phys-capacitor-energy/) | Calculate energy stored in a capacitor E = 0.5*C*V^2. |
| 853 | [`phys-centripetal`](tools/phys-centripetal/) | Calculate centripetal force Fc = m*v^2/r. |
| 854 | [`phys-coulomb-force`](tools/phys-coulomb-force/) | Calculate electrostatic force between two point charges. |
| 855 | [`phys-decibel-ratio`](tools/phys-decibel-ratio/) | Convert power ratio to decibels (dB = 10*log10(P2/P1)). |
| 856 | [`phys-density`](tools/phys-density/) | Calculate density rho = m / V. |
| 857 | [`phys-doppler-shift`](tools/phys-doppler-shift/) | Calculate observed frequency for a moving sound source. |
| 858 | [`phys-escape-velocity`](tools/phys-escape-velocity/) | Calculate escape velocity sqrt(2GM/r). |
| 859 | [`phys-force`](tools/phys-force/) | Calculate force F = m * a (Newton's second law). |
| 860 | [`phys-free-fall`](tools/phys-free-fall/) | Calculate fall distance and final speed after time t. |
| 861 | [`phys-gravity-force`](tools/phys-gravity-force/) | Calculate Newtonian gravitational force between two masses. |
| 862 | [`phys-hookes-law`](tools/phys-hookes-law/) | Calculate spring force F = -k*x and elastic PE = 0.5*k*x^2. |
| 863 | [`phys-ideal-gas-p`](tools/phys-ideal-gas-p/) | Calculate pressure P = nRT / V (SI units). |
| 864 | [`phys-kinetic-energy`](tools/phys-kinetic-energy/) | Calculate kinetic energy KE = 0.5 * m * v^2. |
| 865 | [`phys-momentum`](tools/phys-momentum/) | Calculate linear momentum p = m * v. |
| 866 | [`phys-pendulum-period`](tools/phys-pendulum-period/) | Calculate simple pendulum period T = 2*pi*sqrt(L/g). |
| 867 | [`phys-photon-energy`](tools/phys-photon-energy/) | Calculate photon energy E = h * f (in Joules and eV). |
| 868 | [`phys-potential-energy`](tools/phys-potential-energy/) | Calculate gravitational potential energy PE = m * g * h. |
| 869 | [`phys-power`](tools/phys-power/) | Calculate mechanical power P = W / t. |
| 870 | [`phys-pressure`](tools/phys-pressure/) | Calculate pressure P = F / A. |
| 871 | [`phys-projectile-range`](tools/phys-projectile-range/) | Calculate projectile horizontal range and max height. |
| 872 | [`phys-rc-time`](tools/phys-rc-time/) | Calculate RC circuit time constant tau = R * C. |
| 873 | [`phys-snell-law`](tools/phys-snell-law/) | Calculate refracted angle using Snell's law (degrees). |
| 874 | [`phys-wave-speed`](tools/phys-wave-speed/) | Calculate wave speed v = f * lambda. |
| 875 | [`phys-wavelength`](tools/phys-wavelength/) | Calculate wavelength lambda = v / f. |
| 876 | [`phys-work`](tools/phys-work/) | Calculate mechanical work W = F * d. |
| 877 | [`pomodoro-plan`](tools/pomodoro-plan/) | Print a formatted Pomodoro focus/break schedule. |
| 878 | [`pressure-converter`](tools/pressure-converter/) | Convert pressure between Pa, kPa, bar, psi, and atm. |
| 879 | [`prime-checker`](tools/prime-checker/) | Check if an integer is prime and optionally list primes up to N. |
| 880 | [`prime-factors`](tools/prime-factors/) | Compute the prime factorization of a positive integer. |
| 881 | [`pyramid-calc`](tools/pyramid-calc/) | Calculate volume of a square pyramid. |
| 882 | [`pythagorean-calc`](tools/pythagorean-calc/) | Calculate hypotenuse from two right-triangle legs. |
| 883 | [`quadratic-solver`](tools/quadratic-solver/) | Solve quadratic equations ax^2 + bx + c = 0 (real and complex roots). |
| 884 | [`query-string-parser`](tools/query-string-parser/) | Parse URL query strings into formatted JSON. |
| 885 | [`random-hex-color`](tools/random-hex-color/) | Generate one or more random HEX color codes. |
| 886 | [`random-ipv4-gen`](tools/random-ipv4-gen/) | Generate random IPv4 addresses (documentation/testing use). |
| 887 | [`random-mac-gen`](tools/random-mac-gen/) | Generate random locally-administered MAC addresses. |
| 888 | [`random-picker`](tools/random-picker/) | Randomly pick one or more items from command-line arguments or stdin. |
| 889 | [`ratio-simplify`](tools/ratio-simplify/) | Simplify an integer ratio A:B using GCD. |
| 890 | [`rectangle-calc`](tools/rectangle-calc/) | Calculate area, perimeter, and diagonal of a rectangle. |
| 891 | [`regex-tester`](tools/regex-tester/) | Test a regular expression pattern against text or stdin. |
| 892 | [`regular-polygon-calc`](tools/regular-polygon-calc/) | Calculate area and perimeter of a regular n-gon. |
| 893 | [`roll-10d10`](tools/roll-10d10/) | Roll 10d10 tabletop RPG dice and print rolls and sum. |
| 894 | [`roll-10d100`](tools/roll-10d100/) | Roll 10d100 tabletop RPG dice and print rolls and sum. |
| 895 | [`roll-10d12`](tools/roll-10d12/) | Roll 10d12 tabletop RPG dice and print rolls and sum. |
| 896 | [`roll-10d20`](tools/roll-10d20/) | Roll 10d20 tabletop RPG dice and print rolls and sum. |
| 897 | [`roll-10d4`](tools/roll-10d4/) | Roll 10d4 tabletop RPG dice and print rolls and sum. |
| 898 | [`roll-10d6`](tools/roll-10d6/) | Roll 10d6 tabletop RPG dice and print rolls and sum. |
| 899 | [`roll-10d8`](tools/roll-10d8/) | Roll 10d8 tabletop RPG dice and print rolls and sum. |
| 900 | [`roll-1d10`](tools/roll-1d10/) | Roll 1d10 tabletop RPG dice and print the result and total. |
| 901 | [`roll-1d100`](tools/roll-1d100/) | Roll 1d100 tabletop RPG dice and print the result and total. |
| 902 | [`roll-1d12`](tools/roll-1d12/) | Roll 1d12 tabletop RPG dice and print the result and total. |
| 903 | [`roll-1d20`](tools/roll-1d20/) | Roll 1d20 tabletop RPG dice and print the result and total. |
| 904 | [`roll-1d4`](tools/roll-1d4/) | Roll 1d4 tabletop RPG dice and print the result and total. |
| 905 | [`roll-1d6`](tools/roll-1d6/) | Roll 1d6 tabletop RPG dice and print the result and total. |
| 906 | [`roll-1d8`](tools/roll-1d8/) | Roll 1d8 tabletop RPG dice and print the result and total. |
| 907 | [`roll-2d10`](tools/roll-2d10/) | Roll 2d10 tabletop RPG dice and print the result and total. |
| 908 | [`roll-2d100`](tools/roll-2d100/) | Roll 2d100 tabletop RPG dice and print the result and total. |
| 909 | [`roll-2d12`](tools/roll-2d12/) | Roll 2d12 tabletop RPG dice and print the result and total. |
| 910 | [`roll-2d20`](tools/roll-2d20/) | Roll 2d20 tabletop RPG dice and print the result and total. |
| 911 | [`roll-2d4`](tools/roll-2d4/) | Roll 2d4 tabletop RPG dice and print the result and total. |
| 912 | [`roll-2d6`](tools/roll-2d6/) | Roll 2d6 tabletop RPG dice and print the result and total. |
| 913 | [`roll-2d8`](tools/roll-2d8/) | Roll 2d8 tabletop RPG dice and print the result and total. |
| 914 | [`roll-3d10`](tools/roll-3d10/) | Roll 3d10 tabletop RPG dice and print the result and total. |
| 915 | [`roll-3d100`](tools/roll-3d100/) | Roll 3d100 tabletop RPG dice and print the result and total. |
| 916 | [`roll-3d12`](tools/roll-3d12/) | Roll 3d12 tabletop RPG dice and print the result and total. |
| 917 | [`roll-3d20`](tools/roll-3d20/) | Roll 3d20 tabletop RPG dice and print the result and total. |
| 918 | [`roll-3d4`](tools/roll-3d4/) | Roll 3d4 tabletop RPG dice and print the result and total. |
| 919 | [`roll-3d6`](tools/roll-3d6/) | Roll 3d6 tabletop RPG dice and print the result and total. |
| 920 | [`roll-3d8`](tools/roll-3d8/) | Roll 3d8 tabletop RPG dice and print the result and total. |
| 921 | [`roll-4d10`](tools/roll-4d10/) | Roll 4d10 tabletop RPG dice and print the result and total. |
| 922 | [`roll-4d100`](tools/roll-4d100/) | Roll 4d100 tabletop RPG dice and print the result and total. |
| 923 | [`roll-4d12`](tools/roll-4d12/) | Roll 4d12 tabletop RPG dice and print the result and total. |
| 924 | [`roll-4d20`](tools/roll-4d20/) | Roll 4d20 tabletop RPG dice and print the result and total. |
| 925 | [`roll-4d4`](tools/roll-4d4/) | Roll 4d4 tabletop RPG dice and print the result and total. |
| 926 | [`roll-4d6`](tools/roll-4d6/) | Roll 4d6 tabletop RPG dice and print the result and total. |
| 927 | [`roll-4d8`](tools/roll-4d8/) | Roll 4d8 tabletop RPG dice and print the result and total. |
| 928 | [`roll-5d10`](tools/roll-5d10/) | Roll 5d10 tabletop RPG dice and print the result and total. |
| 929 | [`roll-5d100`](tools/roll-5d100/) | Roll 5d100 tabletop RPG dice and print the result and total. |
| 930 | [`roll-5d12`](tools/roll-5d12/) | Roll 5d12 tabletop RPG dice and print the result and total. |
| 931 | [`roll-5d20`](tools/roll-5d20/) | Roll 5d20 tabletop RPG dice and print the result and total. |
| 932 | [`roll-5d4`](tools/roll-5d4/) | Roll 5d4 tabletop RPG dice and print the result and total. |
| 933 | [`roll-5d6`](tools/roll-5d6/) | Roll 5d6 tabletop RPG dice and print the result and total. |
| 934 | [`roll-5d8`](tools/roll-5d8/) | Roll 5d8 tabletop RPG dice and print the result and total. |
| 935 | [`roll-6d10`](tools/roll-6d10/) | Roll 6d10 tabletop RPG dice and print the result and total. |
| 936 | [`roll-6d100`](tools/roll-6d100/) | Roll 6d100 tabletop RPG dice and print the result and total. |
| 937 | [`roll-6d12`](tools/roll-6d12/) | Roll 6d12 tabletop RPG dice and print the result and total. |
| 938 | [`roll-6d20`](tools/roll-6d20/) | Roll 6d20 tabletop RPG dice and print the result and total. |
| 939 | [`roll-6d4`](tools/roll-6d4/) | Roll 6d4 tabletop RPG dice and print the result and total. |
| 940 | [`roll-6d6`](tools/roll-6d6/) | Roll 6d6 tabletop RPG dice and print the result and total. |
| 941 | [`roll-6d8`](tools/roll-6d8/) | Roll 6d8 tabletop RPG dice and print the result and total. |
| 942 | [`roll-7d10`](tools/roll-7d10/) | Roll 7d10 tabletop RPG dice and print rolls and sum. |
| 943 | [`roll-7d100`](tools/roll-7d100/) | Roll 7d100 tabletop RPG dice and print rolls and sum. |
| 944 | [`roll-7d12`](tools/roll-7d12/) | Roll 7d12 tabletop RPG dice and print rolls and sum. |
| 945 | [`roll-7d20`](tools/roll-7d20/) | Roll 7d20 tabletop RPG dice and print rolls and sum. |
| 946 | [`roll-7d4`](tools/roll-7d4/) | Roll 7d4 tabletop RPG dice and print rolls and sum. |
| 947 | [`roll-7d6`](tools/roll-7d6/) | Roll 7d6 tabletop RPG dice and print rolls and sum. |
| 948 | [`roll-7d8`](tools/roll-7d8/) | Roll 7d8 tabletop RPG dice and print rolls and sum. |
| 949 | [`roll-8d10`](tools/roll-8d10/) | Roll 8d10 tabletop RPG dice and print rolls and sum. |
| 950 | [`roll-8d100`](tools/roll-8d100/) | Roll 8d100 tabletop RPG dice and print rolls and sum. |
| 951 | [`roll-8d12`](tools/roll-8d12/) | Roll 8d12 tabletop RPG dice and print rolls and sum. |
| 952 | [`roll-8d20`](tools/roll-8d20/) | Roll 8d20 tabletop RPG dice and print rolls and sum. |
| 953 | [`roll-8d4`](tools/roll-8d4/) | Roll 8d4 tabletop RPG dice and print rolls and sum. |
| 954 | [`roll-8d6`](tools/roll-8d6/) | Roll 8d6 tabletop RPG dice and print rolls and sum. |
| 955 | [`roll-8d8`](tools/roll-8d8/) | Roll 8d8 tabletop RPG dice and print rolls and sum. |
| 956 | [`roman-numerals`](tools/roman-numerals/) | Convert integers to Roman numerals and vice versa. |
| 957 | [`rot13-cipher`](tools/rot13-cipher/) | Encode or decode text using the ROT13 substitution cipher. |
| 958 | [`rot47-cipher`](tools/rot47-cipher/) | Apply the ROT47 cipher to printable ASCII characters. |
| 959 | [`rpg-kingdom-name`](tools/rpg-kingdom-name/) | Generate random fantasy kingdom names. |
| 960 | [`rpg-npc-trait`](tools/rpg-npc-trait/) | Generate random NPC personality traits. |
| 961 | [`rpg-quest-hook`](tools/rpg-quest-hook/) | Generate random tabletop RPG quest hooks. |
| 962 | [`rpg-tavern-name`](tools/rpg-tavern-name/) | Generate random fantasy tavern names. |
| 963 | [`rpg-weapon-gen`](tools/rpg-weapon-gen/) | Generate random fantasy weapon names. |
| 964 | [`rpg-weather-gen`](tools/rpg-weather-gen/) | Generate random fantasy travel weather conditions. |
| 965 | [`rps-game`](tools/rps-game/) | Play Rock-Paper-Scissors against the computer. |
| 966 | [`scifi-planet-name`](tools/scifi-planet-name/) | Generate random sci-fi planet designations. |
| 967 | [`scifi-ship-name`](tools/scifi-ship-name/) | Generate random sci-fi starship names. |
| 968 | [`sector-area-calc`](tools/sector-area-calc/) | Calculate area and arc length of a circular sector. |
| 969 | [`semver-bump`](tools/semver-bump/) | Bump a semantic version string (major, minor, or patch). |
| 970 | [`slope-calc`](tools/slope-calc/) | Calculate slope and midpoint between two 2D points. |
| 971 | [`slugify-text`](tools/slugify-text/) | Convert arbitrary text into a URL-friendly slug. |
| 972 | [`speed-converter`](tools/speed-converter/) | Convert speeds between m/s, km/h, mph, and knots. |
| 973 | [`sphere-calc`](tools/sphere-calc/) | Calculate volume and surface area of a sphere. |
| 974 | [`square-calc`](tools/square-calc/) | Calculate area, perimeter, and diagonal of a square. |
| 975 | [`startup-name-gen`](tools/startup-name-gen/) | Generate random tech startup name ideas. |
| 976 | [`stats-summary`](tools/stats-summary/) | Compute count, min, max, mean, median, and stdev for numeric inputs. |
| 977 | [`story-prompt-gen`](tools/story-prompt-gen/) | Generate random creative writing or RPG plot prompts. |
| 978 | [`tab-space-converter`](tools/tab-space-converter/) | Convert tabs to spaces or spaces to tabs in text. |
| 979 | [`tarot-drawer`](tools/tarot-drawer/) | Draw 1 or 3 Major Arcana tarot cards with upright/reversed meanings. |
| 980 | [`temp-converter`](tools/temp-converter/) | Convert temperatures between Celsius, Fahrenheit, and Kelvin. |
| 981 | [`text-collapse-spaces`](tools/text-collapse-spaces/) | Collapse consecutive spaces into single spaces. |
| 982 | [`text-deduper`](tools/text-deduper/) | Remove duplicate lines from a file or stdin while preserving order. |
| 983 | [`text-diff-cli`](tools/text-diff-cli/) | Display a unified diff between two text files. |
| 984 | [`text-head-lines`](tools/text-head-lines/) | Print the first 10 lines of input text. |
| 985 | [`text-join-lines`](tools/text-join-lines/) | Join multiple lines into a single space-separated line. |
| 986 | [`text-keep-digits`](tools/text-keep-digits/) | Keep only numeric digits from input text. |
| 987 | [`text-leetspeak`](tools/text-leetspeak/) | Convert text into simple leetspeak (1337). |
| 988 | [`text-line-lengths`](tools/text-line-lengths/) | Show max, min, and average line length. |
| 989 | [`text-number-lines`](tools/text-number-lines/) | Prefix every line of input text with its line number. |
| 990 | [`text-remove-digits`](tools/text-remove-digits/) | Remove all numeric digits from input text. |
| 991 | [`text-remove-punct`](tools/text-remove-punct/) | Remove ASCII punctuation characters from input text. |
| 992 | [`text-repeat-lines`](tools/text-repeat-lines/) | Repeat input text N times (default 3). |
| 993 | [`text-reverser`](tools/text-reverser/) | Reverse text by characters, words, or lines. |
| 994 | [`text-split-sentences`](tools/text-split-sentences/) | Split text roughly into one sentence per line. |
| 995 | [`text-wrapper`](tools/text-wrapper/) | Wrap paragraphs to a specified maximum column width. |
| 996 | [`tictactoe-cli`](tools/tictactoe-cli/) | Interactive 2-player Tic-Tac-Toe game in the terminal. |
| 997 | [`timestamp-converter`](tools/timestamp-converter/) | Convert between Unix epoch timestamps and ISO 8601 UTC strings. |
| 998 | [`timezone-offset`](tools/timezone-offset/) | Convert a UTC HH:MM time to another UTC hour offset. |
| 999 | [`tip-splitter`](tools/tip-splitter/) | Split a restaurant bill with tip percentage among people. |
| 1000 | [`token-gen`](tools/token-gen/) | Generate URL-safe or hex random tokens using secrets. |
| 1001 | [`triangle-solver`](tools/triangle-solver/) | Compute triangle area, perimeter, and angles from three side lengths. |
| 1002 | [`url-encoder`](tools/url-encoder/) | URL-encode or URL-decode strings using urllib.parse. |
| 1003 | [`uuid-gen`](tools/uuid-gen/) | Generate one or more UUIDv4 identifiers. |
| 1004 | [`volume-converter`](tools/volume-converter/) | Convert liquid volume between ml, l, tsp, tbsp, cup, and gal. |
| 1005 | [`vowel-consonant-count`](tools/vowel-consonant-count/) | Count vowels, consonants, digits, and punctuation in text. |
| 1006 | [`weight-converter`](tools/weight-converter/) | Convert weights between mg, g, kg, t, oz, and lb. |
| 1007 | [`word-counter`](tools/word-counter/) | Count lines, words, characters, and reading time of text or files. |
| 1008 | [`word-frequency`](tools/word-frequency/) | Show the most frequent words in text or a file. |

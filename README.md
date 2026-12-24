# python-mini-tools

A collection of standalone Python mini-tools (standard library only, no external dependencies).

- **Total tools:** 267
- **Progress:** See [PROGRESS.md](PROGRESS.md) (266 / 1008 tool PRs merged)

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
| 154 | [`conv-data-kb-to-gb`](tools/conv-data-kb-to-gb/) | Standalone Python mini-tool |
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
| 186 | [`countdown-timer`](tools/countdown-timer/) | Simple terminal countdown timer in seconds. |
| 187 | [`csv-stats`](tools/csv-stats/) | Show row/column count and missing-value statistics for a CSV file. |
| 188 | [`csv-to-json`](tools/csv-to-json/) | Convert a CSV file or stdin into formatted JSON. |
| 189 | [`data-size-converter`](tools/data-size-converter/) | Convert digital storage units (B, KB, MB, GB, TB, KiB, MiB, GiB, TiB). |
| 190 | [`days-between`](tools/days-between/) | Calculate exact days, weeks, and business days between two ISO dates. |
| 191 | [`dice-roller`](tools/dice-roller/) | Roll tabletop RPG dice using standard NdM+K notation. |
| 192 | [`distance-2d-3d`](tools/distance-2d-3d/) | Compute Euclidean distance between two 2D or 3D points. |
| 193 | [`dnd-stat-roller`](tools/dnd-stat-roller/) | Roll a set of 6 D&D 5e ability scores using 4d6 drop lowest. |
| 194 | [`duration-formatter`](tools/duration-formatter/) | Convert seconds into human-readable duration (d, h, m, s). |
| 195 | [`energy-converter`](tools/energy-converter/) | Convert energy between J, kJ, cal, kcal, Wh, and kWh. |
| 196 | [`env-parser`](tools/env-parser/) | Parse a .env file and output key-value pairs as JSON. |
| 197 | [`factorial-comb-perm`](tools/factorial-comb-perm/) | Compute factorial, combinations nCr, and permutations nPr. |
| 198 | [`fantasy-name-gen`](tools/fantasy-name-gen/) | Generate random fantasy character names for RPG campaigns. |
| 199 | [`fibonacci-cli`](tools/fibonacci-cli/) | Generate Fibonacci numbers or get the Nth Fibonacci term. |
| 200 | [`file-tree-printer`](tools/file-tree-printer/) | Print a clean ASCII directory tree up to a specified depth. |
| 201 | [`fraction-reducer`](tools/fraction-reducer/) | Simplify a fraction or perform exact rational arithmetic. |
| 202 | [`gcd-lcm`](tools/gcd-lcm/) | Calculate GCD and LCM for two or more integers. |
| 203 | [`hangman-cli`](tools/hangman-cli/) | Classic terminal Hangman word guessing game. |
| 204 | [`hash-tool`](tools/hash-tool/) | Compute MD5, SHA-1, SHA-256, or SHA-512 hash of text or a file. |
| 205 | [`hex-encoder`](tools/hex-encoder/) | Encode UTF-8 text to hexadecimal or decode hex back to text. |
| 206 | [`html-escaper`](tools/html-escaper/) | Escape or unescape HTML entities in text. |
| 207 | [`http-status-lookup`](tools/http-status-lookup/) | Look up standard HTTP status codes and their meanings. |
| 208 | [`ini-to-json`](tools/ini-to-json/) | Convert an INI config file into JSON. |
| 209 | [`initiative-tracker`](tools/initiative-tracker/) | Sort RPG combatants by rolled or provided initiative values. |
| 210 | [`ip-info-calc`](tools/ip-info-calc/) | Inspect an IPv4 CIDR network (network, broadcast, netmask, host count). |
| 211 | [`json-flattener`](tools/json-flattener/) | Flatten nested JSON objects into dot-separated keys. |
| 212 | [`json-pretty`](tools/json-pretty/) | Pretty-print, validate, or minify JSON from a file or stdin. |
| 213 | [`json-to-csv`](tools/json-to-csv/) | Convert a JSON array of objects to CSV output. |
| 214 | [`jwt-decoder`](tools/jwt-decoder/) | Decode header and payload of a JWT token without verifying signature. |
| 215 | [`leap-year-check`](tools/leap-year-check/) | Check whether one or more years are leap years. |
| 216 | [`length-converter`](tools/length-converter/) | Convert lengths between mm, cm, m, km, in, ft, yd, and mi. |
| 217 | [`line-sorter`](tools/line-sorter/) | Sort lines alphabetically, numerically, by length, or randomly. |
| 218 | [`linear-regression`](tools/linear-regression/) | Fit simple linear regression (y = mx + b) from x,y pairs. |
| 219 | [`loan-emi-calc`](tools/loan-emi-calc/) | Calculate monthly loan payment (EMI), total payment, and total interest. |
| 220 | [`loot-generator`](tools/loot-generator/) | Generate random RPG treasure chests and magical items. |
| 221 | [`lorem-gen`](tools/lorem-gen/) | Generate placeholder Lorem Ipsum paragraphs or sentences. |
| 222 | [`magic-8ball`](tools/magic-8ball/) | Ask a question and receive a classic Magic 8-Ball answer. |
| 223 | [`matrix-ops`](tools/matrix-ops/) | Perform basic JSON matrix operations (add, multiply, transpose). |
| 224 | [`md-table-gen`](tools/md-table-gen/) | Convert CSV input into a formatted Markdown table. |
| 225 | [`md-toc-gen`](tools/md-toc-gen/) | Generate a Markdown Table of Contents from heading lines. |
| 226 | [`morse-translator`](tools/morse-translator/) | Encode text to Morse code or decode Morse code back to text. |
| 227 | [`number-guess-game`](tools/number-guess-game/) | Interactive terminal number guessing game with difficulty levels. |
| 228 | [`ohms-law`](tools/ohms-law/) | Calculate voltage, current, resistance, and power using Ohm's Law. |
| 229 | [`palindrome-checker`](tools/palindrome-checker/) | Check if a word or sentence is a palindrome (ignoring punctuation and case). |
| 230 | [`pangram-checker`](tools/pangram-checker/) | Check if a sentence contains every letter of the English alphabet. |
| 231 | [`password-gen`](tools/password-gen/) | Generate cryptographically strong random passwords. |
| 232 | [`pomodoro-plan`](tools/pomodoro-plan/) | Print a formatted Pomodoro focus/break schedule. |
| 233 | [`pressure-converter`](tools/pressure-converter/) | Convert pressure between Pa, kPa, bar, psi, and atm. |
| 234 | [`prime-checker`](tools/prime-checker/) | Check if an integer is prime and optionally list primes up to N. |
| 235 | [`prime-factors`](tools/prime-factors/) | Compute the prime factorization of a positive integer. |
| 236 | [`quadratic-solver`](tools/quadratic-solver/) | Solve quadratic equations ax^2 + bx + c = 0 (real and complex roots). |
| 237 | [`query-string-parser`](tools/query-string-parser/) | Parse URL query strings into formatted JSON. |
| 238 | [`random-picker`](tools/random-picker/) | Randomly pick one or more items from command-line arguments or stdin. |
| 239 | [`regex-tester`](tools/regex-tester/) | Test a regular expression pattern against text or stdin. |
| 240 | [`roman-numerals`](tools/roman-numerals/) | Convert integers to Roman numerals and vice versa. |
| 241 | [`rot13-cipher`](tools/rot13-cipher/) | Encode or decode text using the ROT13 substitution cipher. |
| 242 | [`rps-game`](tools/rps-game/) | Play Rock-Paper-Scissors against the computer. |
| 243 | [`semver-bump`](tools/semver-bump/) | Bump a semantic version string (major, minor, or patch). |
| 244 | [`slugify-text`](tools/slugify-text/) | Convert arbitrary text into a URL-friendly slug. |
| 245 | [`speed-converter`](tools/speed-converter/) | Convert speeds between m/s, km/h, mph, and knots. |
| 246 | [`stats-summary`](tools/stats-summary/) | Compute count, min, max, mean, median, and stdev for numeric inputs. |
| 247 | [`story-prompt-gen`](tools/story-prompt-gen/) | Generate random creative writing or RPG plot prompts. |
| 248 | [`tab-space-converter`](tools/tab-space-converter/) | Convert tabs to spaces or spaces to tabs in text. |
| 249 | [`tarot-drawer`](tools/tarot-drawer/) | Draw 1 or 3 Major Arcana tarot cards with upright/reversed meanings. |
| 250 | [`temp-converter`](tools/temp-converter/) | Convert temperatures between Celsius, Fahrenheit, and Kelvin. |
| 251 | [`text-deduper`](tools/text-deduper/) | Remove duplicate lines from a file or stdin while preserving order. |
| 252 | [`text-diff-cli`](tools/text-diff-cli/) | Display a unified diff between two text files. |
| 253 | [`text-reverser`](tools/text-reverser/) | Reverse text by characters, words, or lines. |
| 254 | [`text-wrapper`](tools/text-wrapper/) | Wrap paragraphs to a specified maximum column width. |
| 255 | [`tictactoe-cli`](tools/tictactoe-cli/) | Interactive 2-player Tic-Tac-Toe game in the terminal. |
| 256 | [`timestamp-converter`](tools/timestamp-converter/) | Convert between Unix epoch timestamps and ISO 8601 UTC strings. |
| 257 | [`timezone-offset`](tools/timezone-offset/) | Convert a UTC HH:MM time to another UTC hour offset. |
| 258 | [`tip-splitter`](tools/tip-splitter/) | Split a restaurant bill with tip percentage among people. |
| 259 | [`token-gen`](tools/token-gen/) | Generate URL-safe or hex random tokens using secrets. |
| 260 | [`triangle-solver`](tools/triangle-solver/) | Compute triangle area, perimeter, and angles from three side lengths. |
| 261 | [`url-encoder`](tools/url-encoder/) | URL-encode or URL-decode strings using urllib.parse. |
| 262 | [`uuid-gen`](tools/uuid-gen/) | Generate one or more UUIDv4 identifiers. |
| 263 | [`volume-converter`](tools/volume-converter/) | Convert liquid volume between ml, l, tsp, tbsp, cup, and gal. |
| 264 | [`vowel-consonant-count`](tools/vowel-consonant-count/) | Count vowels, consonants, digits, and punctuation in text. |
| 265 | [`weight-converter`](tools/weight-converter/) | Convert weights between mg, g, kg, t, oz, and lb. |
| 266 | [`word-counter`](tools/word-counter/) | Count lines, words, characters, and reading time of text or files. |
| 267 | [`word-frequency`](tools/word-frequency/) | Show the most frequent words in text or a file. |

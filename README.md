# python-mini-tools

A collection of standalone Python mini-tools (standard library only, no external dependencies).

- **Total tools:** 150
- **Progress:** See [PROGRESS.md](PROGRESS.md) (150 / 1008 tool PRs merged)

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
| 69 | [`countdown-timer`](tools/countdown-timer/) | Simple terminal countdown timer in seconds. |
| 70 | [`csv-stats`](tools/csv-stats/) | Show row/column count and missing-value statistics for a CSV file. |
| 71 | [`csv-to-json`](tools/csv-to-json/) | Convert a CSV file or stdin into formatted JSON. |
| 72 | [`data-size-converter`](tools/data-size-converter/) | Convert digital storage units (B, KB, MB, GB, TB, KiB, MiB, GiB, TiB). |
| 73 | [`days-between`](tools/days-between/) | Calculate exact days, weeks, and business days between two ISO dates. |
| 74 | [`dice-roller`](tools/dice-roller/) | Roll tabletop RPG dice using standard NdM+K notation. |
| 75 | [`distance-2d-3d`](tools/distance-2d-3d/) | Compute Euclidean distance between two 2D or 3D points. |
| 76 | [`dnd-stat-roller`](tools/dnd-stat-roller/) | Roll a set of 6 D&D 5e ability scores using 4d6 drop lowest. |
| 77 | [`duration-formatter`](tools/duration-formatter/) | Convert seconds into human-readable duration (d, h, m, s). |
| 78 | [`energy-converter`](tools/energy-converter/) | Convert energy between J, kJ, cal, kcal, Wh, and kWh. |
| 79 | [`env-parser`](tools/env-parser/) | Parse a .env file and output key-value pairs as JSON. |
| 80 | [`factorial-comb-perm`](tools/factorial-comb-perm/) | Compute factorial, combinations nCr, and permutations nPr. |
| 81 | [`fantasy-name-gen`](tools/fantasy-name-gen/) | Generate random fantasy character names for RPG campaigns. |
| 82 | [`fibonacci-cli`](tools/fibonacci-cli/) | Generate Fibonacci numbers or get the Nth Fibonacci term. |
| 83 | [`file-tree-printer`](tools/file-tree-printer/) | Print a clean ASCII directory tree up to a specified depth. |
| 84 | [`fraction-reducer`](tools/fraction-reducer/) | Simplify a fraction or perform exact rational arithmetic. |
| 85 | [`gcd-lcm`](tools/gcd-lcm/) | Calculate GCD and LCM for two or more integers. |
| 86 | [`hangman-cli`](tools/hangman-cli/) | Classic terminal Hangman word guessing game. |
| 87 | [`hash-tool`](tools/hash-tool/) | Compute MD5, SHA-1, SHA-256, or SHA-512 hash of text or a file. |
| 88 | [`hex-encoder`](tools/hex-encoder/) | Encode UTF-8 text to hexadecimal or decode hex back to text. |
| 89 | [`html-escaper`](tools/html-escaper/) | Escape or unescape HTML entities in text. |
| 90 | [`http-status-lookup`](tools/http-status-lookup/) | Look up standard HTTP status codes and their meanings. |
| 91 | [`ini-to-json`](tools/ini-to-json/) | Convert an INI config file into JSON. |
| 92 | [`initiative-tracker`](tools/initiative-tracker/) | Sort RPG combatants by rolled or provided initiative values. |
| 93 | [`ip-info-calc`](tools/ip-info-calc/) | Inspect an IPv4 CIDR network (network, broadcast, netmask, host count). |
| 94 | [`json-flattener`](tools/json-flattener/) | Flatten nested JSON objects into dot-separated keys. |
| 95 | [`json-pretty`](tools/json-pretty/) | Pretty-print, validate, or minify JSON from a file or stdin. |
| 96 | [`json-to-csv`](tools/json-to-csv/) | Convert a JSON array of objects to CSV output. |
| 97 | [`jwt-decoder`](tools/jwt-decoder/) | Decode header and payload of a JWT token without verifying signature. |
| 98 | [`leap-year-check`](tools/leap-year-check/) | Check whether one or more years are leap years. |
| 99 | [`length-converter`](tools/length-converter/) | Convert lengths between mm, cm, m, km, in, ft, yd, and mi. |
| 100 | [`line-sorter`](tools/line-sorter/) | Sort lines alphabetically, numerically, by length, or randomly. |
| 101 | [`linear-regression`](tools/linear-regression/) | Fit simple linear regression (y = mx + b) from x,y pairs. |
| 102 | [`loan-emi-calc`](tools/loan-emi-calc/) | Calculate monthly loan payment (EMI), total payment, and total interest. |
| 103 | [`loot-generator`](tools/loot-generator/) | Generate random RPG treasure chests and magical items. |
| 104 | [`lorem-gen`](tools/lorem-gen/) | Generate placeholder Lorem Ipsum paragraphs or sentences. |
| 105 | [`magic-8ball`](tools/magic-8ball/) | Ask a question and receive a classic Magic 8-Ball answer. |
| 106 | [`matrix-ops`](tools/matrix-ops/) | Perform basic JSON matrix operations (add, multiply, transpose). |
| 107 | [`md-table-gen`](tools/md-table-gen/) | Convert CSV input into a formatted Markdown table. |
| 108 | [`md-toc-gen`](tools/md-toc-gen/) | Generate a Markdown Table of Contents from heading lines. |
| 109 | [`morse-translator`](tools/morse-translator/) | Encode text to Morse code or decode Morse code back to text. |
| 110 | [`number-guess-game`](tools/number-guess-game/) | Interactive terminal number guessing game with difficulty levels. |
| 111 | [`ohms-law`](tools/ohms-law/) | Calculate voltage, current, resistance, and power using Ohm's Law. |
| 112 | [`palindrome-checker`](tools/palindrome-checker/) | Check if a word or sentence is a palindrome (ignoring punctuation and case). |
| 113 | [`pangram-checker`](tools/pangram-checker/) | Check if a sentence contains every letter of the English alphabet. |
| 114 | [`password-gen`](tools/password-gen/) | Generate cryptographically strong random passwords. |
| 115 | [`pomodoro-plan`](tools/pomodoro-plan/) | Print a formatted Pomodoro focus/break schedule. |
| 116 | [`pressure-converter`](tools/pressure-converter/) | Convert pressure between Pa, kPa, bar, psi, and atm. |
| 117 | [`prime-checker`](tools/prime-checker/) | Check if an integer is prime and optionally list primes up to N. |
| 118 | [`prime-factors`](tools/prime-factors/) | Compute the prime factorization of a positive integer. |
| 119 | [`quadratic-solver`](tools/quadratic-solver/) | Solve quadratic equations ax^2 + bx + c = 0 (real and complex roots). |
| 120 | [`query-string-parser`](tools/query-string-parser/) | Parse URL query strings into formatted JSON. |
| 121 | [`random-picker`](tools/random-picker/) | Randomly pick one or more items from command-line arguments or stdin. |
| 122 | [`regex-tester`](tools/regex-tester/) | Test a regular expression pattern against text or stdin. |
| 123 | [`roman-numerals`](tools/roman-numerals/) | Convert integers to Roman numerals and vice versa. |
| 124 | [`rot13-cipher`](tools/rot13-cipher/) | Encode or decode text using the ROT13 substitution cipher. |
| 125 | [`rps-game`](tools/rps-game/) | Play Rock-Paper-Scissors against the computer. |
| 126 | [`semver-bump`](tools/semver-bump/) | Bump a semantic version string (major, minor, or patch). |
| 127 | [`slugify-text`](tools/slugify-text/) | Convert arbitrary text into a URL-friendly slug. |
| 128 | [`speed-converter`](tools/speed-converter/) | Convert speeds between m/s, km/h, mph, and knots. |
| 129 | [`stats-summary`](tools/stats-summary/) | Compute count, min, max, mean, median, and stdev for numeric inputs. |
| 130 | [`story-prompt-gen`](tools/story-prompt-gen/) | Generate random creative writing or RPG plot prompts. |
| 131 | [`tab-space-converter`](tools/tab-space-converter/) | Convert tabs to spaces or spaces to tabs in text. |
| 132 | [`tarot-drawer`](tools/tarot-drawer/) | Draw 1 or 3 Major Arcana tarot cards with upright/reversed meanings. |
| 133 | [`temp-converter`](tools/temp-converter/) | Convert temperatures between Celsius, Fahrenheit, and Kelvin. |
| 134 | [`text-deduper`](tools/text-deduper/) | Remove duplicate lines from a file or stdin while preserving order. |
| 135 | [`text-diff-cli`](tools/text-diff-cli/) | Display a unified diff between two text files. |
| 136 | [`text-reverser`](tools/text-reverser/) | Reverse text by characters, words, or lines. |
| 137 | [`text-wrapper`](tools/text-wrapper/) | Wrap paragraphs to a specified maximum column width. |
| 138 | [`tictactoe-cli`](tools/tictactoe-cli/) | Interactive 2-player Tic-Tac-Toe game in the terminal. |
| 139 | [`timestamp-converter`](tools/timestamp-converter/) | Convert between Unix epoch timestamps and ISO 8601 UTC strings. |
| 140 | [`timezone-offset`](tools/timezone-offset/) | Convert a UTC HH:MM time to another UTC hour offset. |
| 141 | [`tip-splitter`](tools/tip-splitter/) | Split a restaurant bill with tip percentage among people. |
| 142 | [`token-gen`](tools/token-gen/) | Generate URL-safe or hex random tokens using secrets. |
| 143 | [`triangle-solver`](tools/triangle-solver/) | Compute triangle area, perimeter, and angles from three side lengths. |
| 144 | [`url-encoder`](tools/url-encoder/) | URL-encode or URL-decode strings using urllib.parse. |
| 145 | [`uuid-gen`](tools/uuid-gen/) | Generate one or more UUIDv4 identifiers. |
| 146 | [`volume-converter`](tools/volume-converter/) | Convert liquid volume between ml, l, tsp, tbsp, cup, and gal. |
| 147 | [`vowel-consonant-count`](tools/vowel-consonant-count/) | Count vowels, consonants, digits, and punctuation in text. |
| 148 | [`weight-converter`](tools/weight-converter/) | Convert weights between mg, g, kg, t, oz, and lb. |
| 149 | [`word-counter`](tools/word-counter/) | Count lines, words, characters, and reading time of text or files. |
| 150 | [`word-frequency`](tools/word-frequency/) | Show the most frequent words in text or a file. |

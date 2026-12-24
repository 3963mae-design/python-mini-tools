# python-mini-tools

A collection of standalone Python mini-tools (standard library only, no external dependencies).

- **Total tools:** 100
- **Progress:** See [PROGRESS.md](PROGRESS.md) (100 / 1008 tool PRs merged)

## Tools Index

| # | Tool | Description |
|---|------|-------------|
| 1 | [`age-calculator`](tools/age-calculator/) | Calculate exact age in years, months, days, and next birthday countdown. |
| 2 | [`anagram-checker`](tools/anagram-checker/) | Check whether two words or phrases are anagrams. |
| 3 | [`angle-converter`](tools/angle-converter/) | Convert angles between degrees, radians, and gradians. |
| 4 | [`area-converter`](tools/area-converter/) | Convert area between sqm, sqkm, sqft, acre, and hectare. |
| 5 | [`ascii-banner`](tools/ascii-banner/) | Render simple ASCII boxed banner text for terminals. |
| 6 | [`base-converter`](tools/base-converter/) | Convert integers between binary, octal, decimal, and hexadecimal (or any base 2-36). |
| 7 | [`base64-cli`](tools/base64-cli/) | Encode or decode strings using standard Base64. |
| 8 | [`bmi-calculator`](tools/bmi-calculator/) | Calculate Body Mass Index (BMI) and category from weight and height. |
| 9 | [`caesar-cipher`](tools/caesar-cipher/) | Encrypt or decrypt text using the Caesar shift cipher. |
| 10 | [`calendar-cli`](tools/calendar-cli/) | Display a monthly or yearly terminal calendar. |
| 11 | [`card-deck-cli`](tools/card-deck-cli/) | Shuffle and draw cards from a standard 52-card playing deck. |
| 12 | [`case-converter`](tools/case-converter/) | Convert text between snake_case, camelCase, PascalCase, kebab-case, and Title Case. |
| 13 | [`char-frequency`](tools/char-frequency/) | Show character frequency histogram for text or a file. |
| 14 | [`chmod-converter`](tools/chmod-converter/) | Convert Unix file permissions between octal (755) and symbolic (rwxr-xr-x). |
| 15 | [`coin-flip`](tools/coin-flip/) | Flip one or more coins and display summary counts. |
| 16 | [`collatz-seq`](tools/collatz-seq/) | Generate the Collatz (3n+1) sequence and step count for a positive integer. |
| 17 | [`color-converter`](tools/color-converter/) | Convert colors between HEX and RGB formats. |
| 18 | [`compound-interest`](tools/compound-interest/) | Calculate compound interest growth over years. |
| 19 | [`countdown-timer`](tools/countdown-timer/) | Simple terminal countdown timer in seconds. |
| 20 | [`csv-stats`](tools/csv-stats/) | Show row/column count and missing-value statistics for a CSV file. |
| 21 | [`csv-to-json`](tools/csv-to-json/) | Convert a CSV file or stdin into formatted JSON. |
| 22 | [`data-size-converter`](tools/data-size-converter/) | Convert digital storage units (B, KB, MB, GB, TB, KiB, MiB, GiB, TiB). |
| 23 | [`days-between`](tools/days-between/) | Calculate exact days, weeks, and business days between two ISO dates. |
| 24 | [`dice-roller`](tools/dice-roller/) | Roll tabletop RPG dice using standard NdM+K notation. |
| 25 | [`distance-2d-3d`](tools/distance-2d-3d/) | Compute Euclidean distance between two 2D or 3D points. |
| 26 | [`dnd-stat-roller`](tools/dnd-stat-roller/) | Roll a set of 6 D&D 5e ability scores using 4d6 drop lowest. |
| 27 | [`duration-formatter`](tools/duration-formatter/) | Convert seconds into human-readable duration (d, h, m, s). |
| 28 | [`energy-converter`](tools/energy-converter/) | Convert energy between J, kJ, cal, kcal, Wh, and kWh. |
| 29 | [`env-parser`](tools/env-parser/) | Parse a .env file and output key-value pairs as JSON. |
| 30 | [`factorial-comb-perm`](tools/factorial-comb-perm/) | Compute factorial, combinations nCr, and permutations nPr. |
| 31 | [`fantasy-name-gen`](tools/fantasy-name-gen/) | Generate random fantasy character names for RPG campaigns. |
| 32 | [`fibonacci-cli`](tools/fibonacci-cli/) | Generate Fibonacci numbers or get the Nth Fibonacci term. |
| 33 | [`file-tree-printer`](tools/file-tree-printer/) | Print a clean ASCII directory tree up to a specified depth. |
| 34 | [`fraction-reducer`](tools/fraction-reducer/) | Simplify a fraction or perform exact rational arithmetic. |
| 35 | [`gcd-lcm`](tools/gcd-lcm/) | Calculate GCD and LCM for two or more integers. |
| 36 | [`hangman-cli`](tools/hangman-cli/) | Classic terminal Hangman word guessing game. |
| 37 | [`hash-tool`](tools/hash-tool/) | Compute MD5, SHA-1, SHA-256, or SHA-512 hash of text or a file. |
| 38 | [`hex-encoder`](tools/hex-encoder/) | Encode UTF-8 text to hexadecimal or decode hex back to text. |
| 39 | [`html-escaper`](tools/html-escaper/) | Escape or unescape HTML entities in text. |
| 40 | [`http-status-lookup`](tools/http-status-lookup/) | Look up standard HTTP status codes and their meanings. |
| 41 | [`ini-to-json`](tools/ini-to-json/) | Convert an INI config file into JSON. |
| 42 | [`initiative-tracker`](tools/initiative-tracker/) | Sort RPG combatants by rolled or provided initiative values. |
| 43 | [`ip-info-calc`](tools/ip-info-calc/) | Inspect an IPv4 CIDR network (network, broadcast, netmask, host count). |
| 44 | [`json-flattener`](tools/json-flattener/) | Flatten nested JSON objects into dot-separated keys. |
| 45 | [`json-pretty`](tools/json-pretty/) | Pretty-print, validate, or minify JSON from a file or stdin. |
| 46 | [`json-to-csv`](tools/json-to-csv/) | Convert a JSON array of objects to CSV output. |
| 47 | [`jwt-decoder`](tools/jwt-decoder/) | Decode header and payload of a JWT token without verifying signature. |
| 48 | [`leap-year-check`](tools/leap-year-check/) | Check whether one or more years are leap years. |
| 49 | [`length-converter`](tools/length-converter/) | Convert lengths between mm, cm, m, km, in, ft, yd, and mi. |
| 50 | [`line-sorter`](tools/line-sorter/) | Sort lines alphabetically, numerically, by length, or randomly. |
| 51 | [`linear-regression`](tools/linear-regression/) | Fit simple linear regression (y = mx + b) from x,y pairs. |
| 52 | [`loan-emi-calc`](tools/loan-emi-calc/) | Calculate monthly loan payment (EMI), total payment, and total interest. |
| 53 | [`loot-generator`](tools/loot-generator/) | Generate random RPG treasure chests and magical items. |
| 54 | [`lorem-gen`](tools/lorem-gen/) | Generate placeholder Lorem Ipsum paragraphs or sentences. |
| 55 | [`magic-8ball`](tools/magic-8ball/) | Ask a question and receive a classic Magic 8-Ball answer. |
| 56 | [`matrix-ops`](tools/matrix-ops/) | Perform basic JSON matrix operations (add, multiply, transpose). |
| 57 | [`md-table-gen`](tools/md-table-gen/) | Convert CSV input into a formatted Markdown table. |
| 58 | [`md-toc-gen`](tools/md-toc-gen/) | Generate a Markdown Table of Contents from heading lines. |
| 59 | [`morse-translator`](tools/morse-translator/) | Encode text to Morse code or decode Morse code back to text. |
| 60 | [`number-guess-game`](tools/number-guess-game/) | Interactive terminal number guessing game with difficulty levels. |
| 61 | [`ohms-law`](tools/ohms-law/) | Calculate voltage, current, resistance, and power using Ohm's Law. |
| 62 | [`palindrome-checker`](tools/palindrome-checker/) | Check if a word or sentence is a palindrome (ignoring punctuation and case). |
| 63 | [`pangram-checker`](tools/pangram-checker/) | Check if a sentence contains every letter of the English alphabet. |
| 64 | [`password-gen`](tools/password-gen/) | Generate cryptographically strong random passwords. |
| 65 | [`pomodoro-plan`](tools/pomodoro-plan/) | Print a formatted Pomodoro focus/break schedule. |
| 66 | [`pressure-converter`](tools/pressure-converter/) | Convert pressure between Pa, kPa, bar, psi, and atm. |
| 67 | [`prime-checker`](tools/prime-checker/) | Check if an integer is prime and optionally list primes up to N. |
| 68 | [`prime-factors`](tools/prime-factors/) | Compute the prime factorization of a positive integer. |
| 69 | [`quadratic-solver`](tools/quadratic-solver/) | Solve quadratic equations ax^2 + bx + c = 0 (real and complex roots). |
| 70 | [`query-string-parser`](tools/query-string-parser/) | Parse URL query strings into formatted JSON. |
| 71 | [`random-picker`](tools/random-picker/) | Randomly pick one or more items from command-line arguments or stdin. |
| 72 | [`regex-tester`](tools/regex-tester/) | Test a regular expression pattern against text or stdin. |
| 73 | [`roman-numerals`](tools/roman-numerals/) | Convert integers to Roman numerals and vice versa. |
| 74 | [`rot13-cipher`](tools/rot13-cipher/) | Encode or decode text using the ROT13 substitution cipher. |
| 75 | [`rps-game`](tools/rps-game/) | Play Rock-Paper-Scissors against the computer. |
| 76 | [`semver-bump`](tools/semver-bump/) | Bump a semantic version string (major, minor, or patch). |
| 77 | [`slugify-text`](tools/slugify-text/) | Convert arbitrary text into a URL-friendly slug. |
| 78 | [`speed-converter`](tools/speed-converter/) | Convert speeds between m/s, km/h, mph, and knots. |
| 79 | [`stats-summary`](tools/stats-summary/) | Compute count, min, max, mean, median, and stdev for numeric inputs. |
| 80 | [`story-prompt-gen`](tools/story-prompt-gen/) | Generate random creative writing or RPG plot prompts. |
| 81 | [`tab-space-converter`](tools/tab-space-converter/) | Convert tabs to spaces or spaces to tabs in text. |
| 82 | [`tarot-drawer`](tools/tarot-drawer/) | Draw 1 or 3 Major Arcana tarot cards with upright/reversed meanings. |
| 83 | [`temp-converter`](tools/temp-converter/) | Convert temperatures between Celsius, Fahrenheit, and Kelvin. |
| 84 | [`text-deduper`](tools/text-deduper/) | Remove duplicate lines from a file or stdin while preserving order. |
| 85 | [`text-diff-cli`](tools/text-diff-cli/) | Display a unified diff between two text files. |
| 86 | [`text-reverser`](tools/text-reverser/) | Reverse text by characters, words, or lines. |
| 87 | [`text-wrapper`](tools/text-wrapper/) | Wrap paragraphs to a specified maximum column width. |
| 88 | [`tictactoe-cli`](tools/tictactoe-cli/) | Interactive 2-player Tic-Tac-Toe game in the terminal. |
| 89 | [`timestamp-converter`](tools/timestamp-converter/) | Convert between Unix epoch timestamps and ISO 8601 UTC strings. |
| 90 | [`timezone-offset`](tools/timezone-offset/) | Convert a UTC HH:MM time to another UTC hour offset. |
| 91 | [`tip-splitter`](tools/tip-splitter/) | Split a restaurant bill with tip percentage among people. |
| 92 | [`token-gen`](tools/token-gen/) | Generate URL-safe or hex random tokens using secrets. |
| 93 | [`triangle-solver`](tools/triangle-solver/) | Compute triangle area, perimeter, and angles from three side lengths. |
| 94 | [`url-encoder`](tools/url-encoder/) | URL-encode or URL-decode strings using urllib.parse. |
| 95 | [`uuid-gen`](tools/uuid-gen/) | Generate one or more UUIDv4 identifiers. |
| 96 | [`volume-converter`](tools/volume-converter/) | Convert liquid volume between ml, l, tsp, tbsp, cup, and gal. |
| 97 | [`vowel-consonant-count`](tools/vowel-consonant-count/) | Count vowels, consonants, digits, and punctuation in text. |
| 98 | [`weight-converter`](tools/weight-converter/) | Convert weights between mg, g, kg, t, oz, and lb. |
| 99 | [`word-counter`](tools/word-counter/) | Count lines, words, characters, and reading time of text or files. |
| 100 | [`word-frequency`](tools/word-frequency/) | Show the most frequent words in text or a file. |

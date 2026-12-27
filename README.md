# PY Hex Color Palette

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python: 3.x](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![CI](https://github.com/webkolog/py-hex-color-palette/actions/workflows/python-tests.yml/badge.svg)](https://github.com/webkolog/py-hex-color-palette/actions)

<!-- GitHub Actions Test Status Badge -->
[![Run Tests](https://github.com/webkolog/py-hex-color-palette/actions/workflows/test.yml/badge.svg)](https://github.com/webkolog/py-hex-color-palette/actions)

<!-- Python Version Compatibility -->
[![Python Version](https://img.shields.io/badge/python-%3E%3D%203.6-3776AB.svg)](https://www.python.org/)

<!-- License Badge -->
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

<!-- Latest Release -->
[![Latest Stable Version](https://img.shields.io/github/v/release/webkolog/py-hex-color-palette?color=blue)](https://github.com/webkolog/py-hex-color-palette/releases)

<!-- Downloads Badge -->
[![Total Downloads](https://img.shields.io/github/downloads/webkolog/py-hex-color-palette/total.svg)](https://github.com/webkolog/py-hex-color-palette/releases)

**Version:** 1.0

**Created Date:** 2026-12-28

**Last Updated:** 2026-12-28

**Compatibility:** Python 3.6+

**Created By:** Ali Candan ([@webkolog](https://github.com/webkolog))

**Website:** [http://webkolog.net](http://webkolog.net)

**Copyright:** (c) 2026 Ali Candan

**License:** MIT License ([http://mit-license.org](http://mit-license.org))

---

**PY Hex Color Palette** is a lightweight Python 3.6+ command-line script that generates random 6-digit hexadecimal colors, evaluates average RGB brightness to classify each swatch as `light` or `dark`, and renders live color blocks in terminals supporting 24-bit truecolor ANSI escape sequences.

## Installation

Clone the repository and run the script directly using Python:

```bash
git clone https://github.com/webkolog/py-hex-color-palette.git
cd py-hex-color-palette
python3 py-hex-color-palette.py

```

## Usage

### Run the Palette Generator

Execute `py-hex-color-palette.py` to generate and display 5 random colors with their hex code and brightness classification:

```bash
python3 py-hex-color-palette.py

```

### Core Functions & Logic

The script uses Python's built-in `random` module and standard hex/integer conversions:

* `rand_hex()`: Picks 6 random characters from `"0123456789ABCDEF"` and returns a `#RRGGBB` string.
* **RGB Channel Parsing**: Splits the hex string into red (`h[1:3]`), green (`h[3:5]`), and blue (`h[5:]`) components using `int(..., 16)`.
* **Brightness Mood (`light` / `dark`)**: Computes integer average brightness `(r + g + b) // 3` and marks values greater than `128` as `"light"` and others as `"dark"`.
* **ANSI Truecolor Output**: Uses `\033[48;2;{r};{g};{b}m` for background color and resets formatting before printing the hex value and mood.

## Example Usages

### Default 5-Color Terminal Output

```bash
python3 py-hex-color-palette.py

```

Example terminal output format:

```text
[Color Swatch] #3A9FD8light
[Color Swatch] #1E242Bdark

```

### Generating More Colors in a Custom Loop

You can adjust the loop count in `py-hex-color-palette.py` to print more or fewer swatches:

```python
for _ in range(10):
	h = rand_hex()
	r, g, b = int(h[1:3], 16), int(h[3:5], 16), int(h[5:], 16)
	mood = "light" if (r + g + b) // 3 > 128 else "dark"
	print(f"\033[48;2;{r};{g};{b}m  \033[0m {h} ({mood})")

```

### Reusing `rand_hex()` in Another Script

```python
from random import choice

def rand_hex():
	hex_digits = "0123456789ABCDEF"
	rand_chars = [choice(hex_digits) for _ in range(6)]
	return "#" + "".join(rand_chars)

palette = [rand_hex() for _ in range(6)]
print(palette)

```

## Terminal & Code Notes

* **24-Bit ANSI Support**: Live background color blocks (`\033[48;2;r;g;bm`) require a terminal emulator that supports 24-bit truecolor escape sequences.
* **Escape Sequence Formatting**: In the initial script snippet, `033[0m` appears as literal text after the space; using `\033[0m` properly resets ANSI formatting so subsequent terminal text is not tinted.

## Dependencies

This script uses only the Python standard library (`random`). No external third-party packages are required.

## License

This PY Hex Color Palette script is open-source software licensed under the [MIT license](https://mit-license.org/).

```text
MIT License

Copyright (c) 2026 Ali Candan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
SOFTWARE.

```

## Contributing

Contributions are welcome! If you find any bugs or have suggestions for improvements, please `feel free to open an issue or submit a pull request on the GitHub repository.`

## Support

For any questions or support regarding **PY Hex Color Palette**, you can refer to the project's GitHub repository (`https://github.com/webkolog/py-hex-color-palette`) or contact the author.

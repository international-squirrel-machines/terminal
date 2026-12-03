# ISM Terminal

[#17](https://github.com/squirelworks/international-squirrel-machines/issues/17) covers the terminal design. The first host reference is an 80-column, 24-row plain-text serial display with configurable dimensions. A future display adapter can render the rows returned by `screen()`. Keyboard events, serial link settings, a display controller, and enclosure selection remain open.

`TextTerminal.feed(bytes)` accepts consecutive chunks of UTF-8. Invalid sequences produce replacement characters, including incomplete input at `finish()`. A line feed advances to the next row at column zero. Carriage return and backspace move the cursor without erasing characters. The next printable character overwrites at the cursor or wraps at the right margin. The oldest row scrolls out when the buffer fills. Characters occupy one logical cell each in this reference. ANSI sequences, tabs, and variable-width glyph layout are outside the plain-text contract.

```python
from terminal.text_terminal import TextTerminal

terminal = TextTerminal(columns=12, rows=3)
terminal.feed(b"ISM ready\r\n")
print(terminal.screen())  # ('ISM ready', '')
```

"""Bounded, transport-independent text buffer for the ISM terminal."""

import codecs


class TextTerminal:
    def __init__(self, columns: int = 80, rows: int = 24):
        if type(columns) is not int or type(rows) is not int or min(columns, rows) < 1:
            raise ValueError("columns and rows must be positive integers")
        self.columns = columns
        self.rows = rows
        self._decoder = codecs.getincrementaldecoder("utf-8")("replace")
        self._lines = [[]]
        self._column = 0
        self._finished = False

    def _newline(self):
        self._lines.append([])
        if len(self._lines) > self.rows:
            del self._lines[0]
        self._column = 0

    def _consume(self, text):
        for char in text:
            if char == "\r":
                self._column = 0
            elif char == "\n":
                self._newline()
            elif char == "\b":
                self._column = max(0, self._column - 1)
            elif char.isprintable():
                if self._column == self.columns:
                    self._newline()
                line = self._lines[-1]
                if self._column < len(line):
                    line[self._column] = char
                else:
                    line.append(char)
                self._column += 1

    def feed(self, data: bytes) -> None:
        if self._finished:
            raise RuntimeError("terminal stream has ended")
        if not isinstance(data, bytes):
            raise TypeError("terminal input must be bytes")
        self._consume(self._decoder.decode(data))

    def finish(self) -> None:
        if not self._finished:
            self._consume(self._decoder.decode(b"", final=True))
            self._finished = True

    def screen(self) -> tuple[str, ...]:
        return tuple("".join(line) for line in self._lines)

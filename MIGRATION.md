# Host scaffold migration

The pinned [source scaffold](https://github.com/squirelworks/international-squirrel-machines/tree/1e7f6c93bb9fa88a6060b67d5cb8532861da5914/terminal) contains host-side Python and design notes. Serial transport, keyboard input, display hardware and enclosure remain open.

The standalone initial commit preserves the exact source directory as the repository root. CI checks both original file hashes and reproduces text wrapping, carriage return, incremental UTF-8 and incomplete-sequence replacement. Each successful run uploads `terminal-host-parity` with the two revisions, per-file SHA-256 digests and the outputs produced from each checkout.

From this repository's root, with the original repository checked out at the pinned revision, run:

```sh
python3 -B .github/verify_host_scaffold.py /path/to/original/terminal host-parity.json
```

In the standalone checkout, import the example as `from text_terminal import TextTerminal`.

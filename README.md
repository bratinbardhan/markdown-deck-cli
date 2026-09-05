# markdown-deck-cli

Zero-dependency Python CLI that converts simple Markdown files separated by `---` into single-file HTML slide decks.

Usage:
    python deck.py examples/intro_graphs.md --theme ivory
    python deck.py examples/dbms_basics.md --theme slate --watch

Run tests:
    python -m unittest test_parser.py

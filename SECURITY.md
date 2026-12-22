# Security

## What the scripts can touch

- `deck.py` reads your text file and the pictures and logo it names. It writes the HTML, the contact sheet and the export files, by default next to your file.
- The check, the contact sheet and the exports start the Chrome or Edge already on your machine, headless, with a throwaway profile. They talk to it over `127.0.0.1` only.
- `build --open` opens the finished deck in your default browser.
- Nothing is uploaded and nothing is fetched. A built deck loads nothing from the network.

## Custom drawings

`@custom` puts your own SVG or HTML into the deck as written. Read a `deck.md` from someone else before you build and open it.

## Report a problem

Use "Report a vulnerability" on the Security tab of this repository (GitHub private vulnerability report). Do not open a public issue for it.

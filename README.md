# Store Monitor

Python CLI prototype that checks provided store URLs on demand and reports HTTP status and response time. No continuous monitoring or alerts yet.

## Overview

Store Monitor is a starter project for checking whether websites and online stores are up and responding. A store that is down or slow loses sales, so this tool makes it easy to check store availability and response time from the command line. It checks the URLs you provide when you run it, and it is developed in the context of [PawzioShop](https://www.pawzioshop.com), my own live online store.

## Current status

Early starter implementation. `main.py` currently checks one or more URLs using plain Python with no external dependencies, reporting HTTP status and response time for each.

## What it does today

- Checks whether a website or store is reachable
- Reports the HTTP status code for each URL
- Measures response time in milliseconds
- Accepts multiple URLs and a configurable timeout from the command line

## How to run

Check the default store:

```bash
python main.py
```

Check specific websites:

```bash
python main.py https://www.pawzioshop.com https://example.com
```

Set a custom timeout (seconds):

```bash
python main.py --timeout 5 https://www.pawzioshop.com
```

Example output:

```text
OK   https://www.pawzioshop.com - HTTP 200 in 842 ms
```

## Project structure

```text
.
├── main.py    # URL availability and response-time checker (starter implementation)
└── README.md
```

## Roadmap

- [ ] Scheduled checks with uptime history
- [ ] Alerts by email or messaging when a store goes down
- [ ] Broken-link and key-page checks (home, product, checkout)
- [ ] Response-time reports and slow-page warnings
- [ ] Simple status dashboard

## Author

Built by [Nicolas Araújo](https://github.com/devniczin) — Web Developer

- Website: [nicolas-araujo.pages.dev](https://nicolas-araujo.pages.dev/en)
- Email: [araujosfcontato@gmail.com](mailto:araujosfcontato@gmail.com)
- LinkedIn: [linkedin.com/in/nicolasaraujocc](https://www.linkedin.com/in/nicolasaraujocc/)

PawzioShop is my own store, not a client.


## Input / Process / Output

- **Input:** One or more URLs to check.
- **Process:** An HTTP request to each URL, with a configurable timeout.
- **Output:** `OK` with the HTTP status and response time, or `CHECK` with the error when a URL does not respond as expected.

## Limitations

- Reachability only — it checks that a URL responds, not page content, checkout, or correctness.

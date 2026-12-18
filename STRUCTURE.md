# Structure

The law of Tajikistan: the Constitution in `konstitutsiya/`, every other act in the folder of its kind, named in
Tajik as the Ministry of Justice register ("Адлия") groups them, and a few shared files.

## Top-level folders

- `konstitutsiya/`: the Constitution (Конститутсияи (Сарқонуни) Ҷумҳурии Тоҷикистон).
- `kodeksho/<name>/`: the codes, 45 folders (`kodeksho/kodeksi-andoz/` is the Tax Code; its 2004 and 2012 codes are
  `kodeksi-andoz-2004/` and `kodeksi-andoz-2012/`; `kodeksho/kodeksi-grazhdanii-qismi-i/` is Part I of the Civil Code).
- `qonunhoi-konstitutsioni/<name>/`: the constitutional laws, 31 folders.
- `qonunho/`: the laws: `qonunho/<year>/<number>-<name>/` for the 531 laws from the Ministry of Justice register, by
  year of adoption, and `qonunho/<name>/` for the 97 laws from andoz.tj and WIPO Lex, whose year of adoption the
  record does not hold for all of them (`qonunho/qonuni-dar-borai-ikhtiro/`).
- `qarorhoi-hukumat/`: government resolutions, `qarorhoi-hukumat/<year>/<number>-<name>/` (11,695) and
  `qarorhoi-hukumat/<name>/` for the 39 from andoz.tj and WIPO Lex.
- `qarorhoi-shuroi-vaziron/`: resolutions of the Council (Cabinet) of Ministers, by year (740), and one at
  `qarorhoi-shuroi-vaziron/<name>/`.
- `farmonhoi-prezident/<year>/` (1,419) and `farmoishhoi-prezident/<year>/` (1): decrees and orders of the President.
- `qarorhoi-majlisi-oli/<year>/` (1,057): resolutions of the Majlisi Oli.
- `qarorhoi-plenumi-sudi-oli/<year>/` (46) and `qarorhoi-plenumi-sudi-oli-iqtisodi/<year>/` (4): resolutions of the
  plenums of the Supreme Court and the Supreme Economic Court.
- `farmoishhoi-prokurori-generali/<year>/` (25): orders of the Prosecutor General.
- `sanadhoi-digar/`: other acts (ministry and agency rules, regulations and instructions), by year (3,487), and
  `sanadhoi-digar/<name>/` for the 12 rules from WIPO Lex.
- `data/`: tables (`laws.csv`, `versions.json`, `commits.csv`, `repo.json`) and `folders.json`, which gives each act
  moved on 2026-12-17 its folder; `paths.json` holds the same map, with the rules for a new act's folder, in the form
  the shared publisher reads.
- `tools/`: the fetch, parse, build and check scripts; `on.py` reads a law on a given day.
- `vulnerabilities/` and `visualisations/`: placeholders, each with a `README.md`.

A year folder is the year of adoption the register gives. An act whose kind folder has no year for it sits directly
in the kind folder, beside the year folders.

Until 2026-12-17 the codes, the constitutional laws and the acts from andoz.tj and WIPO Lex (225 folders) were at the
top of the repository (`kodeksi-andoz/`, `qonuni-dar-borai-ikhtiro/`). The commit `Layout: the 225 law folders from
the top level into their kinds` moved them, file for file, with no change to any text, so commits before it hold the
old paths: `git log --follow kodeksho/kodeksi-andoz/art-001.md` follows a file across the move, and `tools/on.py`
takes either name (`kodeksi-andoz` or `kodeksho/kodeksi-andoz`) and reads either layout.

## Inside a law folder

- `README.md`: the act's provisions and how often each changed.
- `art-001.md`, ...: one file per article; `bob-01.md`, ...: chapter headings; `preamble.md`.
- `matn.md` (`Матн`, the text) instead of article files, for an act with no articles.

## Top-level files

- `README.md` (Tajik) and `README.en.md`: what the repository is and the commands.
- `REPRODUCE.md`: how the history was built, every act with its versions, the checks.
- `corpus.json` and `jurisdiction.json`: describe the corpus for tools that read several Lexifina law repositories.
- `LICENSE`.

## How commits are dated

Each commit is dated noon in Dushanbe on the day the version took effect, with the `In-force:` trailer giving the day
exactly. Read one act with `git log -- kodeksho/<name> <name>` (both paths, for the commits before the move) or
`python tools/on.py <date> <name> [article]`.

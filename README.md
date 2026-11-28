# yaml-lint-kit

Minimal YAML sanity checker: tabs, duplicate keys, trailing spaces, plus an
optional indent-consistency pass. Python 3.9+, stdlib only.

## Pakai

```bash
python3 lint_yaml.py config.yaml
python3 lint_yaml.py .github/workflows/*.yml --quiet
```

Tiap masalah dicetak `file:line: jenis: pesan`. Exit code `0` kalau bersih,
`1` kalau ada temuan - aman dipakai di pre-commit hook atau CI.

Opsi:

- `--quiet` - sembunyikan detail, cuma tampilkan ringkasan per file

## Contoh output

```
config.yaml:2: duplicate: duplicate key 'a' (first at line 1)
config.yaml:4: tab: tab character (YAML forbids indentation tabs)
config.yaml:5: trailing: trailing whitespace
config.yaml: 3 problem(s)
```

## Batasan

Bukan parser YAML penuh. Tidak mengecek anchor/alias, multi-document (`---`),
maupun tipe data - hanya hal-hal yang paling sering bikin YAML gagal diparse.
Untuk validasi semantik pakai `python3 -c "import yaml,sys;yaml.safe_load(open(sys.argv[1]))" file.yaml`.

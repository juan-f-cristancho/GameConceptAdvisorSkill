#!/usr/bin/env python3
"""
aggregate_steam_tags.py
=======================

Pre-procesa el dataset de Steam (games.json del autor "fronkonstin"
o equivalente con la misma estructura) y produce un CSV ligero
con agregados mensuales por tag y tier de reseñas positivas.

USO
---

1) Modo descubrimiento — lista los tags más usados:

    python aggregate_steam_tags.py games.json --discover
    python aggregate_steam_tags.py games.json --discover --top 100 --min-year 2020

2) Modo análisis — genera el CSV agregado para los tags que elijas:

    python aggregate_steam_tags.py games.json --tags "Roguelike Deckbuilder" "Soulslike"
    python aggregate_steam_tags.py games.json --tags "Roguelike Deckbuilder" --min-year 2019

OUTPUT
------

CSV con una fila por (mes, tag) y conteos por tier:
    month, tag, total_releases, t1_under_100, t2_100_499, t3_500_999, t4_1k_4999, t5_5k_plus

NOTAS
-----

- Stdlib puro. No necesita pandas ni instalar nada.
- 'positive' (votos positivos) se usa como proxy de éxito, igual que en
  el video de Design Diary y el artículo de Eastshade Studios.
- Si tu máquina tiene menos de 4-6 GB de RAM disponibles, considera
  usar ijson para streaming (ver comentario al final del archivo).
"""

import json
import csv
import sys
import argparse
from datetime import datetime
from collections import defaultdict, Counter


TIER_THRESHOLDS = [
    (100,           't1_under_100'),
    (500,           't2_100_499'),
    (1000,          't3_500_999'),
    (5000,          't4_1k_4999'),
    (float('inf'),  't5_5k_plus'),
]
TIER_NAMES = [name for _, name in TIER_THRESHOLDS]

DATE_FORMATS = [
    '%b %d, %Y',    # "Oct 31, 2024"
    '%d %b, %Y',    # "31 Oct, 2024"
    '%B %d, %Y',    # "October 31, 2024"
    '%Y-%m-%d',     # "2024-10-31"
    '%b %Y',        # "Oct 2024"  (lanzamientos sin día)
    '%Y',           # "2024"      (último recurso)
]


def get_tier(positive_count):
    """Devuelve el nombre del tier según el conteo de reseñas positivas."""
    for threshold, name in TIER_THRESHOLDS:
        if positive_count < threshold:
            return name
    return TIER_NAMES[-1]


def parse_date(date_str):
    """Intenta varios formatos de fecha; devuelve datetime o None."""
    if not date_str or not isinstance(date_str, str):
        return None
    s = date_str.strip()
    if not s or s.lower() in ('coming soon', 'tba', 'to be announced', ''):
        return None
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(s, fmt)
        except ValueError:
            continue
    return None


def load_dataset(path):
    """Carga el dataset completo a memoria. Para 150MB necesita ~1-2 GB de RAM."""
    print(f"Loading {path}...", file=sys.stderr)
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    print(f"  {len(data):,} games loaded", file=sys.stderr)
    return data


def get_game_tags(game):
    """Extrae el set de tags de un juego, manejando dict o list."""
    tags = game.get('tags', {})
    if isinstance(tags, dict):
        return set(tags.keys())
    if isinstance(tags, list):
        return set(tags)
    return set()


def discover_tags(data, top_n=50, min_year=2018):
    """Imprime los tags más comunes entre lanzamientos desde min_year."""
    counter = Counter()
    no_date = 0
    too_old = 0
    for app_id, game in data.items():
        date = parse_date(game.get('release_date', ''))
        if not date:
            no_date += 1
            continue
        if date.year < min_year:
            too_old += 1
            continue
        for tag in get_game_tags(game):
            counter[tag] += 1

    print(f"\nTop {top_n} tags (lanzamientos desde {min_year}):\n", file=sys.stderr)
    for tag, count in counter.most_common(top_n):
        print(f"  {count:>6}  {tag}")
    print(f"\nDescartados: {no_date:,} sin fecha parseable, {too_old:,} antes de {min_year}.\n",
          file=sys.stderr)


def aggregate(data, target_tags, min_year=2018):
    """Devuelve dict[(month, tag)] -> dict[tier_name -> count]."""
    counts = defaultdict(lambda: defaultdict(int))
    target_set = set(target_tags)
    matched = 0
    skipped_no_date = 0
    skipped_no_match = 0

    for app_id, game in data.items():
        date = parse_date(game.get('release_date', ''))
        if not date or date.year < min_year:
            skipped_no_date += 1
            continue

        positive = game.get('positive', 0)
        try:
            positive = int(positive)
        except (ValueError, TypeError):
            positive = 0

        game_tags = get_game_tags(game)
        matching = game_tags & target_set
        if not matching:
            skipped_no_match += 1
            continue

        month = date.strftime('%Y-%m')
        tier = get_tier(positive)
        for tag in matching:
            counts[(month, tag)][tier] += 1
            matched += 1

    print(f"  {matched:,} game-tag matches", file=sys.stderr)
    print(f"  ({skipped_no_date:,} sin fecha o muy antiguos, "
          f"{skipped_no_match:,} sin ningún tag objetivo)", file=sys.stderr)
    return counts


def write_csv(counts, output_path):
    """Escribe los agregados al CSV final."""
    rows = []
    for (month, tag), tier_counts in counts.items():
        row = {
            'month': month,
            'tag': tag,
            'total_releases': sum(tier_counts.values()),
        }
        for name in TIER_NAMES:
            row[name] = tier_counts.get(name, 0)
        rows.append(row)

    rows.sort(key=lambda r: (r['tag'], r['month']))

    with open(output_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(
            f,
            fieldnames=['month', 'tag', 'total_releases'] + TIER_NAMES,
        )
        writer.writeheader()
        writer.writerows(rows)

    print(f"\nWrote {len(rows):,} rows to {output_path}", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(
        description='Agrega el dataset de Steam por mes, tag y tier de reseñas positivas.'
    )
    parser.add_argument('input', help='Ruta a games.json')
    parser.add_argument('--discover', action='store_true',
                        help='Modo descubrimiento: lista los tags más comunes')
    parser.add_argument('--top', type=int, default=50,
                        help='Cuántos tags mostrar en --discover (default 50)')
    parser.add_argument('--tags', nargs='+',
                        help='Tags a analizar (usa la ortografía exacta de --discover)')
    parser.add_argument('--min-year', type=int, default=2018,
                        help='Año mínimo de lanzamiento a incluir (default 2018)')
    parser.add_argument('--output', default='tag_monthly_aggregates.csv',
                        help='Ruta del CSV de salida')
    args = parser.parse_args()

    data = load_dataset(args.input)

    if args.discover:
        discover_tags(data, top_n=args.top, min_year=args.min_year)
        return

    if not args.tags:
        print("ERROR: provee --tags o usa --discover para listar tags disponibles.",
              file=sys.stderr)
        sys.exit(1)

    counts = aggregate(data, args.tags, min_year=args.min_year)
    write_csv(counts, args.output)


if __name__ == '__main__':
    main()


# ---------------------------------------------------------------------
# Si el JSON no cabe en RAM (típicamente <4 GB libres), reemplaza
# load_dataset() por una versión streaming con `pip install ijson`:
#
#   import ijson
#   def load_dataset(path):
#       with open(path, 'rb') as f:
#           # 'kvitems' itera sobre el dict raíz como (key, value)
#           return dict(ijson.kvitems(f, ''))
#
# Eso lee el archivo en streaming pero al final igual construye el dict
# completo. Para procesamiento totalmente en streaming, refactoriza
# discover_tags y aggregate para iterar directamente sobre kvitems
# en vez de cargar todo a memoria primero.
# ---------------------------------------------------------------------

# -*- coding: utf-8 -*-
import csv
import logging


REQUIRED_COLUMNS = {"title", "ctr", "retention_rate"}


def read_csv_files(file_paths):
 
    rows = []

    for path in file_paths:

        try:
            with open(path, newline="", encoding="utf-8") as f:

                reader = csv.DictReader(f)

                if not reader.fieldnames:
                    logging.warning(f"{path}: empty or invalid CSV header")
                    continue

                if not REQUIRED_COLUMNS.issubset(reader.fieldnames):
                    logging.warning(
                        f"{path}: missing required columns {REQUIRED_COLUMNS}"
                    )
                    continue

                for i, row in enumerate(reader, start=1):

                    try:
                       
                        parsed_row = {
                            "title": row["title"], 
                            "ctr": float(row["ctr"]), 
                            "retention_rate": float(row["retention_rate"]),                         }

                        rows.append(parsed_row)

                    except (ValueError, TypeError):
                        # ≈сли данные некорректные Ч логируем и пропускаем строку
                        logging.warning(
                            f"{path}: invalid data at line {i}, skipping row"
                        )
                        continue

        except FileNotFoundError:

            logging.warning(f"{path}: file not found, skipping")    # ‘айл не найден Ч warning и пропуск
            continue

        except csv.Error as e:
            
            logging.warning(f"{path}: CSV parsing error: {e}")  # ќшибка парсинга CSV
            continue

        except Exception as e:
            # Ћюба€ друга€ ошибка
            logging.warning(f"{path}: unexpected error: {e}")
            continue

    return rows

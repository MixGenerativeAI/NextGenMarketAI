import csv
from pathlib import Path

import typer
from business.services import BusinessCategoryService

cli = typer.Typer()


def load_csv_to_db(csv_file: str):
    with open(csv_file, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            data = {
                "category_name": row["category_name"],
                "description": row["description"],
            }
            defaults = {
                "category_name": row["category_name"],
                "description": row["description"],
            }
            BusinessCategoryService().update_or_create(data=data, defaults=defaults)


@cli.command()
def insert_business_categories():
    """Insert business categories from the pre-filled CSV"""
    CSV_FILE = Path("aibackend/pre_filled_data/business_category.csv")
    load_csv_to_db(CSV_FILE)
    typer.echo(f"✅ Data inserted from {CSV_FILE}")


if __name__ == "__main__":
    cli()

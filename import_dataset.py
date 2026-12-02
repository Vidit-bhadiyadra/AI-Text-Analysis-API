import csv

from app.database.connection import SessionLocal
from app.database.models import Document


CSV_PATH = "data/bbc_news.csv"


def import_dataset():
    db = SessionLocal()

    try:
        with open(
            CSV_PATH,
            "r",
            encoding="utf-8",
            newline=""
        ) as file:

            reader = csv.DictReader(file)

            documents = []

            for index, row in enumerate(reader, start=1):

                category = row["category"].strip()
                content = row["text"].strip()

                if not content:
                    continue

                document = Document(
                    title=f"{category}_{index}",
                    content=content
                )

                documents.append(document)

            db.add_all(documents)
            db.commit()

            print(
                f"Successfully imported {len(documents)} documents."
            )

    except Exception as e:
        db.rollback()
        print("Import failed:")
        print(e)

    finally:
        db.close()


if __name__ == "__main__":
    import_dataset()
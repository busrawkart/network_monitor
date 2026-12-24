
from app import create_app, db
from sqlalchemy import inspect


app = create_app()

with app.app_context():

    inspector = inspect(db.engine)
    tables = inspector.get_table_names()

    print(f"Total table count: {len(tables)}")

    for table_name in sorted(tables):

        print(f"\n{'=' * 60}")
        print(f"TABLE: {table_name}")
        print(f"{'=' * 60}")

        columns = inspector.get_columns(table_name)

        for column in columns:
            print(
                f"Column: {column['name']:<25} "
                f"Type: {str(column['type']):<20} "
                f"Required: {not column['nullable']} "
                f"Default: {column['default']}"
            )

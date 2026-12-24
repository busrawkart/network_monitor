
from app import create_app, db
from sqlalchemy import inspect, UniqueConstraint


def normalize_action(action):
    if action is None:
        return None

    return action.upper()


def normalize_predicate(predicate):
    if predicate is None:
        return None

    return (
        str(predicate)
        .upper()
        .replace(" ", "")
        .replace("\n", "")
        .replace("\t", "")
        .replace("(", "")
        .replace(")", "")
    )


app = create_app()

with app.app_context():

    inspector = inspect(db.engine)

    database_tables = set(inspector.get_table_names())
    model_tables = set(db.metadata.tables.keys())

    print("DATABASE AND MODEL COMPARISON")

    print("\nTABLE CHECK")
    print("In database but not in models:", database_tables - model_tables)
    print("In models but not in database:", model_tables - database_tables)

    for table_name in sorted(database_tables & model_tables):

        print(f"\n--- {table_name} ---")

        database_columns = {
            column["name"]: column
            for column in inspector.get_columns(table_name)
        }

        model_table = db.metadata.tables[table_name]
        model_columns = model_table.columns

        # Column checks
        for column_name, db_column in database_columns.items():

            if column_name not in model_columns:
                print(f"MISSING MODEL COLUMN: {column_name}")
                continue

            model_column = model_columns[column_name]

            db_type = db_column["type"].compile(
                dialect=db.engine.dialect
            )

            model_type = model_column.type.compile(
                dialect=db.engine.dialect
            )

            if db_type.upper() != model_type.upper():
                print(
                    f"TYPE MISMATCH: {column_name} | "
                    f"Database: {db_type} | Model: {model_type}"
                )

            if db_column["nullable"] != model_column.nullable:
                print(
                    f"NULLABILITY MISMATCH: {column_name} | "
                    f"Database: {db_column['nullable']} | "
                    f"Model: {model_column.nullable}"
                )

        for column_name in model_columns.keys():
            if column_name not in database_columns:
                print(f"MISSING DATABASE COLUMN: {column_name}")

        # Primary key checks
        db_pk = tuple(
            inspector.get_pk_constraint(table_name).get(
                "constrained_columns", []
            ) or []
        )

        model_pk = tuple(
            column.name
            for column in model_table.primary_key.columns
        )

        if db_pk != model_pk:
            print(
                f"PRIMARY KEY MISMATCH | "
                f"Database: {db_pk} | Model: {model_pk}"
            )

        # Unique constraint checks
        db_unique_constraints = {
            tuple(constraint["column_names"])
            for constraint in inspector.get_unique_constraints(table_name)
        }

        model_unique_constraints = {
            tuple(column.name for column in constraint.columns)
            for constraint in model_table.constraints
            if isinstance(constraint, UniqueConstraint)
        }

        if db_unique_constraints != model_unique_constraints:
            print("UNIQUE CONSTRAINT MISMATCH")
            print("Database:", db_unique_constraints)
            print("Model:", model_unique_constraints)

        # Index checks
        database_unique_constraints = {
            constraint["name"]
            for constraint in inspector.get_unique_constraints(table_name)
        }

        database_indexes = {
            index["name"]: index
            for index in inspector.get_indexes(table_name)
            if index["name"] not in database_unique_constraints
        }

        model_indexes = {
            index.name: index
            for index in model_table.indexes
        }

        for index_name in sorted(database_indexes.keys() - model_indexes.keys()):
            print(f"INDEX MISSING IN MODEL: {index_name}")

        for index_name in sorted(model_indexes.keys() - database_indexes.keys()):
            print(f"INDEX MISSING IN DATABASE: {index_name}")

        for index_name in sorted(database_indexes.keys() & model_indexes.keys()):

            db_index = database_indexes[index_name]
            model_index = model_indexes[index_name]

            db_columns = tuple(db_index["column_names"] or [])
            model_index_columns = tuple(
                column.name for column in model_index.columns
            )

            db_unique = db_index["unique"]
            model_unique = model_index.unique

            db_options = db_index.get("dialect_options") or {}
            db_predicate = db_options.get("postgresql_where")

            model_predicate = model_index.dialect_options[
                "postgresql"
            ].get("where")

            if db_columns != model_index_columns:
                print(
                    f"INDEX COLUMN MISMATCH: {index_name} | "
                    f"Database: {db_columns} | "
                    f"Model: {model_index_columns}"
                )

            if db_unique != model_unique:
                print(
                    f"INDEX UNIQUE MISMATCH: {index_name} | "
                    f"Database: {db_unique} | "
                    f"Model: {model_unique}"
                )

            if normalize_predicate(db_predicate) != normalize_predicate(
                model_predicate
            ):
                print(
                    f"INDEX PREDICATE MISMATCH: {index_name} | "
                    f"Database: {db_predicate} | "
                    f"Model: {model_predicate}"
                )

        # Default value checks
        for column_name, db_column in database_columns.items():

            if column_name not in model_columns:
                continue

            model_column = model_columns[column_name]

            db_default = db_column["default"]
            model_default = model_column.server_default

            if db_default is not None or model_default is not None:

                model_default_value = (
                    str(model_default.arg)
                    if model_default is not None
                    else None
                )

                print(f"DEFAULT CHECK: {table_name}.{column_name}")
                print(f"Database default: {db_default}")
                print(f"Model default: {model_default_value}")

        # Foreign key checks
        db_fks = set()

        for fk in inspector.get_foreign_keys(table_name):
            options = fk.get("options") or {}

            db_fks.add((
                tuple(fk["constrained_columns"]),
                fk["referred_table"],
                tuple(fk["referred_columns"]),
                normalize_action(options.get("ondelete"))
            ))

        model_fks = set()

        for constraint in model_table.foreign_key_constraints:

            elements = list(constraint.elements)

            model_fks.add((
                tuple(element.parent.name for element in elements),
                elements[0].column.table.name,
                tuple(element.column.name for element in elements),
                normalize_action(elements[0].ondelete)
            ))

        if db_fks != model_fks:
            print("FOREIGN KEY MISMATCH")
            print("Database:", db_fks)
            print("Model:", model_fks)

    print("\nComparison completed.")

import argparse

from schema.schema_map_loader import SchemaMapLoader
from schema.schema_map_saver import SchemaMapSaver


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Load JSON schema files from a directory and save as a single integrated JSON file."
    )
    input_group = parser.add_mutually_exclusive_group(required=True)
    input_group.add_argument(
        "--input_dir",
        help="Path to the directory containing JSON schema files.",
    )
    input_group.add_argument(
        "--input_file",
        help="Path to a single JSON schema file.",
    )
    parser.add_argument(
        "--output",
        required=True,
        help="Path to the output integrated JSON file.",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        default=False,
        help="Overwrite the output file if it already exists.",
    )
    args = parser.parse_args()

    if args.input_dir:
        schema_map = SchemaMapLoader.load_dir(args.input_dir)
    else:
        schema_map = SchemaMapLoader.load_file(args.input_file)

    print(f"Loaded {len(schema_map)} schemas: {schema_map.names()}")

    saver = SchemaMapSaver(schema_map)
    saver.save(args.output, overwrite=args.overwrite)

    print(f"Saved integrated schema to {args.output}")


if __name__ == "__main__":
    main()

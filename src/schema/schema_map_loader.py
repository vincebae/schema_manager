import json
from pathlib import Path

from schema.schema_map import SchemaMap


class SchemaMapLoader:
    """Loads JSON schema files into a SchemaMap."""

    @staticmethod
    def load_dir(directory: str | Path) -> SchemaMap:
        """Load all JSON schema files from a directory and return a SchemaMap."""
        schema_map = SchemaMap()
        for path in sorted(Path(directory).glob("*.json")):
            with open(path) as f:
                schema = json.load(f)
            name = schema.get("name", path.stem)
            schema_map.add(name, schema)
        return schema_map

    @staticmethod
    def load_file(file_path: str | Path) -> SchemaMap:
        """Load a single JSON schema file and return a SchemaMap."""
        path = Path(file_path)
        schema_map = SchemaMap()
        with open(path) as f:
            schema = json.load(f)
        name = schema.get("name", path.stem)
        schema_map.add(name, schema)
        return schema_map
import json
from pathlib import Path

from schema.schema_map import SchemaMap


class SchemaMapSaver:
    """Serializes a SchemaMap to a JSON file."""

    def __init__(self, schema_map: SchemaMap) -> None:
        self._schema_map = schema_map

    def save(self, path: str | Path, *, overwrite: bool = False, indent: int = 2) -> None:
        """Save the schema map to a JSON file.

        Raises FileExistsError if the file already exists and overwrite is False.
        """
        path = Path(path)
        if path.exists() and not overwrite:
            raise FileExistsError(
                f"Output file already exists: {path}. Use --overwrite to overwrite."
            )
        with open(path, "w") as f:
            json.dump(self._schema_map.to_dict(), f, indent=indent)
            f.write("\n")
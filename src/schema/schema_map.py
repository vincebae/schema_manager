class SchemaMap:
    """A mapping from function/tool names to their JSON schemas."""

    def __init__(self, schemas: dict[str, dict] | None = None) -> None:
        self._schemas: dict[str, dict] = dict(schemas) if schemas else {}

    def add(self, name: str, schema: dict) -> None:
        """Add a schema with the given function name."""
        self._schemas[name] = schema

    def get(self, name: str) -> dict | None:
        """Get a schema by function name."""
        return self._schemas.get(name)

    def to_dict(self) -> dict[str, dict]:
        """Return the schemas as a plain dictionary."""
        return dict(self._schemas)

    def names(self) -> list[str]:
        """Return all registered function names."""
        return list(self._schemas.keys())

    def __contains__(self, name: str) -> bool:
        return name in self._schemas

    def __getitem__(self, name: str) -> dict:
        return self._schemas[name]

    def __len__(self) -> int:
        return len(self._schemas)

    def __repr__(self) -> str:
        return f"SchemaMap({list(self._schemas.keys())})"
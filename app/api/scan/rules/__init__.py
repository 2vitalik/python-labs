"""The rules, a module per family of cards. A module registers itself on import — a new file needs no line anywhere."""
import importlib
import pkgutil

LLM: dict[str, str] = {}  # slug → what to ask the model: syntax alone does not tell
MANUAL: dict[str, str] = {}  # slug → why the code does not show it, a line for the student

for m in pkgutil.iter_modules(__path__):
    mod = importlib.import_module(f"{__name__}.{m.name}")
    LLM |= getattr(mod, "LLM", {})
    MANUAL |= getattr(mod, "MANUAL", {})

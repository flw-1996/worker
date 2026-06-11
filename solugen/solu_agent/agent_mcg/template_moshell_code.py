

from . import context
import importlib
import pkgutil

ALL_TEMPLATES = {}

for _, module_name, _ in pkgutil.iter_modules(context.__path__):
    module = importlib.import_module(f'.context.{module_name}', package=__package__)
    for attr_name in dir(module):
        if attr_name.isupper() and isinstance(getattr(module, attr_name), dict):
            ALL_TEMPLATES.update(getattr(module, attr_name))

ALIASES = getattr(importlib.import_module('.context.template_alias', package=__package__), 'ALIASES', {})

def get_aliases_info():
    lines = ["## Aliases"]
    for key, value in ALIASES.items():
        lines.append(f"- {key}: {value}")
    return "\n".join(lines)

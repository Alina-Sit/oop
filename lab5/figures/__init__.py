import importlib
import pkgutil

from .base import Figure, all_figures, find_figure, register

for _info in pkgutil.iter_modules(__path__):
    if _info.name != "base":
        importlib.import_module("." + _info.name, __name__)

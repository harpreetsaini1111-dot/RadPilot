from .module_generator import ModuleGenerator
from .page_generator import PageGenerator

# Later we'll add:
# from .widget_generator import WidgetGenerator
# from .dialog_generator import DialogGenerator
# from .service_generator import ServiceGenerator


COMMANDS = {
    "module": ModuleGenerator(),
    "page": PageGenerator(),
}

from placeholders import replace_placeholders
from template_loader import load_template
from template_writer import write_file


def generate(template_name, destination, values):

    template = load_template(template_name)

    output = replace_placeholders(template, values)

    write_file(destination, output)

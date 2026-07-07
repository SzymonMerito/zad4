import json
from jinja2 import Template

def generate_code():
    with open("interface.json", "r") as f:
        data_definition = json.load(f)

    with open("template.py.jinja2", "r") as f:
        template_content = f.read()

    template = Template(template_content)
    generated_code = template.render(data_definition)

    output_filename = "generated_codec.py"
    with open(output_filename, "w") as f:
        f.write(generated_code)
    
    print(f"Wygenerowano: {output_filename}")

if __name__ == "__main__":
    generate_code()
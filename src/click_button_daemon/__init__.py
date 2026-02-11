
from argparse import ArgumentParser
from pathlib import Path
from json import load
from jsonschema import validate
from time import sleep


schema = {
    "type": "object",
    "properties": {
        "program_path":  {"type" : "string"},
        "program_title":  {"type" : "string"},
        "button_title":  {"type" : "string"},
        "interval":  {"type" : "number"},
    }
}

def is_json_file(file_path:str):
    file_exist = Path(file_path).is_file()

    if not file_exist:
        return False
    
    file = open(file_path)

    is_json = False

    try:
        json = load(file)

        validate(instance=json, schema=schema)

        is_json =  True
    except:
        is_json =  False
    finally:
        file.close()
        return is_json

def get_config(file_path:str):
    config_file = open(file_path)

    config = load(config_file)

    return config

def main():

    parser = ArgumentParser(description="Open up GUI interface and click the button every n-time")

    parser.add_argument("config_file", type=str, help="Config file path")

    args = parser.parse_args()

    is_correct_json = is_json_file(args.config_file)

    if not is_correct_json:
        print("Is file does not correct json")
        exit(1)
    
    config = get_config(args.config_file)
    print(config)

    while True:
        print("HElllo")
        sleep(config["interval"])





    
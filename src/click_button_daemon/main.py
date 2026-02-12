
from argparse import ArgumentParser
from pathlib import Path
from json import load
from jsonschema import validate
from time import sleep
from pywinauto import Application
from signal import signal, SIGINT


schema = {
    "type": "object",
    "properties": {
        "program_path":  {"type" : "string"},
        "program_title":  {"type" : "string"},
        "button_title":  {"type" : "string"},
        "interval":  {"type" : "number"},
    },
    "required": ["program_path", "program_title", "button_title", "interval"], 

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

def is_application_work(title:str):
    try:
        Application(backend="win32").connect(title_re=title)
        return True
    except:
        return False
    
def close_application(title:str):
    app = Application(backend="win32").connect(title=title) 

    main_window = app.window(title=title)

    main_window.close()

def start_app(app_path:str):
    return Application(backend="win32").start(app_path)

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

        if is_application_work(config["program_title"]):
            close_application(config["program_title"])

        app = start_app(config["program_path"])

        button = app.child_window(title=config["button_title"])

        button.click()

        sleep(config["interval"])

def quit():



    exit(0)

if __name__ == "__main__":
    signal(SIGINT, quit)
    main()
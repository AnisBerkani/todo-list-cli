from io_handler import InputHandler, OutPutHandler
from app_controller import App

def main():
    input_handler = InputHandler()
    output_handler = OutPutHandler()

    app = App(input_handler, output_handler)
    app.run()

if __name__ == "__main__":
    main%()
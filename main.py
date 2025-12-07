import sys
import settings
import importlib

class App():
    def __init__(self):
        self.agent = None
        self.memory = None

        self.initialize_agent()
    
    def initialize_agent(self):
        model_type = settings.model_type
        module = importlib.import_module(f"integrations.models.{model_type.lower()}")
        model_class = getattr(module, f"{model_type}Model")
        self.agent = model_class(
            api_key=settings.model_api_key,
            model_name=settings.model_name
            )

    def process_input(self, text):
        """
        Function to process the user's input.
        You can replace this with any logic you need (e.g., data validation,
        calculations, database operations, etc.).
        """
        response = self.agent.invoke(text)
        print(f"Response:\n\n{response.content}")
        

    def start(self):
        """
        Continuously takes user input until a KeyboardInterrupt (Ctrl+C).
        """
        print("--- Start Input Processor ---")
        print("Enter text and press Enter. Press **Ctrl+C** to exit.")
        print("-----------------------------")

        total_inputs = 0
        total_chars = 0

        try:
            # An infinite loop that runs until stopped by an interrupt
            while True:
                # Use input() to capture text from the command line
                user_input = input("\nEnter text: ")

                if user_input:
                    # Process the non-empty input
                    self.process_input(user_input)
                else:
                    print("\t(Input was empty. Please enter some text or press Ctrl+C to stop.)")

        except KeyboardInterrupt:
            # This block executes when Ctrl+C is pressed
            print("\n\n--- Stopping... ---")
            print(f"**KeyboardInterrupt** detected. Exiting loop.")
        finally:
            # Code here runs cleanup, regardless of whether an exception occurred
            print("--- Program Finished ---")

if __name__ == "__main__":
    app = App()
    app.start()
import threading
from model import convert_pdf_to_word


class AppController:
    def __init__(self, view):
        self.view = view
        self.view.on_convert = self.start_conversion

    def start_conversion(self, pdf_path, output_path):
        self.view.show_converting()
        thread = threading.Thread(target=self._run_conversion,
                                  args=(pdf_path, output_path), daemon=True)
        thread.start()

    def _run_conversion(self, pdf_path, output_path):
        try:
            result = convert_pdf_to_word(pdf_path, output_path)
            self.view.show_success(result)
        except Exception as e:
            self.view.show_error(str(e))

    def run(self):
        self.view.run()

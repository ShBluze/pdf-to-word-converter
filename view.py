import argparse
import os
import sys


class CLIView:
    def __init__(self):
        self.parser = argparse.ArgumentParser(description="Conversor de PDF a Word")
        self.parser.add_argument("pdf", help="Ruta del archivo PDF a convertir")
        self.parser.add_argument("-o", "--output", help="Ruta del archivo Word de salida (opcional)")

    def get_args(self):
        return self.parser.parse_args()

    def show_info(self, message):
        print(message)

    def show_error(self, message):
        print(f"Error: {message}", file=sys.stderr)


try:
    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk

    class GUIView:
        def __init__(self):
            self.root = tk.Tk()
            self.root.title("Conversor PDF a Word")
            self.root.geometry("520x320")
            self.root.resizable(False, False)

            self.input_path = tk.StringVar()
            self.output_path = tk.StringVar()
            self.on_convert = None

            self.center_window()
            self.setup_ui()

        def center_window(self):
            self.root.update_idletasks()
            w = self.root.winfo_width()
            h = self.root.winfo_height()
            x = (self.root.winfo_screenwidth() // 2) - (w // 2)
            y = (self.root.winfo_screenheight() // 2) - (h // 2)
            self.root.geometry(f"{w}x{h}+{x}+{y}")

        def setup_ui(self):
            main_frame = ttk.Frame(self.root, padding="20")
            main_frame.pack(fill=tk.BOTH, expand=True)

            ttk.Label(main_frame, text="Conversor PDF a Word",
                      font=("Arial", 16, "bold")).pack(pady=(0, 20))

            pdf_frame = ttk.LabelFrame(main_frame, text="Archivo PDF", padding="10")
            pdf_frame.pack(fill=tk.X, pady=(0, 10))

            pdf_entry = ttk.Entry(pdf_frame, textvariable=self.input_path, state="readonly")
            pdf_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))

            ttk.Button(pdf_frame, text="Seleccionar PDF",
                       command=self.select_pdf).pack(side=tk.RIGHT)

            output_frame = ttk.LabelFrame(main_frame, text="Guardar como Word", padding="10")
            output_frame.pack(fill=tk.X, pady=(0, 20))

            output_entry = ttk.Entry(output_frame, textvariable=self.output_path, state="readonly")
            output_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))

            ttk.Button(output_frame, text="Guardar como...",
                       command=self.select_output).pack(side=tk.RIGHT)

            self.progress = ttk.Progressbar(main_frame, mode="indeterminate")
            self.progress.pack(fill=tk.X, pady=(0, 10))

            self.convert_btn = ttk.Button(main_frame, text="Convertir",
                                           command=self.on_convert_click)
            self.convert_btn.pack(pady=(0, 10))

            self.status_label = ttk.Label(main_frame,
                                           text="Selecciona un archivo PDF para comenzar",
                                           foreground="gray")
            self.status_label.pack()

        def select_pdf(self):
            file_path = filedialog.askopenfilename(
                title="Seleccionar archivo PDF",
                filetypes=[("Archivos PDF", "*.pdf"), ("Todos los archivos", "*.*")]
            )
            if file_path:
                self.input_path.set(file_path)
                base = os.path.splitext(file_path)[0]
                self.output_path.set(f"{base}.docx")
                self.status_label.config(text="Archivo seleccionado. Listo para convertir.",
                                         foreground="gray")

        def select_output(self):
            if not self.input_path.get():
                messagebox.showwarning("Advertencia", "Primero selecciona un archivo PDF.")
                return

            file_path = filedialog.asksaveasfilename(
                title="Guardar archivo Word como",
                defaultextension=".docx",
                filetypes=[("Documento Word", "*.docx"), ("Todos los archivos", "*.*")],
                initialfile=os.path.basename(self.output_path.get() or "documento.docx")
            )
            if file_path:
                self.output_path.set(file_path)

        def on_convert_click(self):
            if not self.input_path.get():
                messagebox.showerror("Error", "Por favor selecciona un archivo PDF.")
                return
            if not self.output_path.get():
                messagebox.showerror("Error", "Por favor especifica el archivo de salida.")
                return
            if self.on_convert:
                self.on_convert(self.input_path.get(), self.output_path.get())

        def show_converting(self):
            self.convert_btn.config(state="disabled")
            self.progress.start()
            self.status_label.config(text="Convirtiendo... por favor espera.", foreground="blue")

        def show_success(self, output_path):
            self.progress.stop()
            self.convert_btn.config(state="normal")
            self.status_label.config(text="¡Conversion completada exitosamente!", foreground="green")
            messagebox.showinfo("Exito",
                f"El archivo se ha convertido correctamente.\n\nGuardado en:\n{output_path}")

        def show_error(self, error_message):
            self.progress.stop()
            self.convert_btn.config(state="normal")
            self.status_label.config(text="Error en la conversion.", foreground="red")
            messagebox.showerror("Error", f"Ocurrio un error:\n\n{error_message}")

        def run(self):
            self.root.mainloop()

except ImportError:
    pass

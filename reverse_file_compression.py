import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox, ttk


class ReverseFileCompressionApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Reverse File Compression")
        self.root.geometry("560x320")
        self.root.resizable(False, False)

        self.input_path_var = tk.StringVar()
        self.output_path_var = tk.StringVar()
        self.target_size_var = tk.StringVar()
        self.current_size_var = tk.StringVar(value="Current size: -")
        self.status_var = tk.StringVar(value="Pick a file to begin.")

        self._build_ui()

    def _build_ui(self) -> None:
        frame = ttk.Frame(self.root, padding=16)
        frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(frame, text="Reverse File Compression", font=("Segoe UI", 16, "bold")).grid(
            row=0, column=0, columnspan=3, sticky="w", pady=(0, 12)
        )

        ttk.Label(frame, text="Input file:").grid(row=1, column=0, sticky="w")
        ttk.Entry(frame, textvariable=self.input_path_var, width=52).grid(row=2, column=0, columnspan=2, sticky="we", pady=(2, 8))
        ttk.Button(frame, text="Browse...", command=self.pick_input_file).grid(row=2, column=2, padx=(8, 0), sticky="e")

        ttk.Label(frame, textvariable=self.current_size_var).grid(row=3, column=0, columnspan=3, sticky="w", pady=(0, 8))

        ttk.Label(frame, text="Output file:").grid(row=4, column=0, sticky="w")
        ttk.Entry(frame, textvariable=self.output_path_var, width=52).grid(row=5, column=0, columnspan=2, sticky="we", pady=(2, 8))
        ttk.Button(frame, text="Save as...", command=self.pick_output_file).grid(row=5, column=2, padx=(8, 0), sticky="e")

        ttk.Label(frame, text="Target size in MB:").grid(row=6, column=0, sticky="w")
        ttk.Entry(frame, textvariable=self.target_size_var, width=20).grid(row=7, column=0, sticky="w", pady=(2, 12))

        ttk.Button(frame, text="Inflate File", command=self.inflate_file).grid(row=8, column=0, sticky="w")
        ttk.Label(frame, textvariable=self.status_var, foreground="#1f4f7f").grid(row=9, column=0, columnspan=3, sticky="w", pady=(14, 0))

        frame.columnconfigure(0, weight=1)
        frame.columnconfigure(1, weight=1)

    def pick_input_file(self) -> None:
        path = filedialog.askopenfilename(title="Choose file to inflate")
        if not path:
            return

        self.input_path_var.set(path)
        self.current_size_var.set(f"Current size: {self._format_bytes(os.path.getsize(path))}")

        if not self.output_path_var.get().strip():
            root, ext = os.path.splitext(path)
            self.output_path_var.set(f"{root}.inflated{ext}")

        self.status_var.set("File selected. Enter your target size.")

    def pick_output_file(self) -> None:
        input_path = self.input_path_var.get().strip()
        default_name = "inflated_file.bin"

        if input_path:
            base = os.path.basename(input_path)
            root, ext = os.path.splitext(base)
            default_name = f"{root}.inflated{ext}"

        path = filedialog.asksaveasfilename(title="Save inflated file as", initialfile=default_name)
        if path:
            self.output_path_var.set(path)

    def inflate_file(self) -> None:
        input_path = self.input_path_var.get().strip()
        output_path = self.output_path_var.get().strip()
        target_mb_text = self.target_size_var.get().strip()

        if not input_path or not os.path.isfile(input_path):
            messagebox.showerror("Missing file", "Pick a valid input file first.")
            return

        if not output_path:
            messagebox.showerror("Missing output", "Pick where to save the inflated file.")
            return

        try:
            target_mb = float(target_mb_text)
            if target_mb <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid size", "Target size must be a positive number in MB.")
            return

        source_size = os.path.getsize(input_path)
        target_size = int(target_mb * 1024 * 1024)

        if target_size <= source_size:
            messagebox.showerror(
                "Target too small",
                f"Target must be larger than current size ({self._format_bytes(source_size)}).",
            )
            return

        try:
            shutil.copyfile(input_path, output_path)
            bytes_to_add = target_size - source_size
            self._append_zero_bytes(output_path, bytes_to_add)
        except Exception as exc:
            messagebox.showerror("Inflation failed", f"Could not inflate file:\n{exc}")
            self.status_var.set("Inflation failed.")
            return

        final_size = os.path.getsize(output_path)
        self.status_var.set(f"Done. Output size: {self._format_bytes(final_size)}")
        messagebox.showinfo("Success", f"Inflated file saved to:\n{output_path}")

    @staticmethod
    def _append_zero_bytes(path: str, total_bytes: int) -> None:
        chunk = b"\0" * (1024 * 1024)
        with open(path, "ab") as file_obj:
            while total_bytes > 0:
                write_size = min(len(chunk), total_bytes)
                file_obj.write(chunk[:write_size])
                total_bytes -= write_size

    @staticmethod
    def _format_bytes(size: int) -> str:
        units = ["B", "KB", "MB", "GB", "TB"]
        size_float = float(size)
        idx = 0
        while size_float >= 1024 and idx < len(units) - 1:
            size_float /= 1024
            idx += 1
        return f"{size_float:.2f} {units[idx]}"


def main() -> None:
    root = tk.Tk()
    style = ttk.Style(root)
    style.theme_use("clam")
    app = ReverseFileCompressionApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()

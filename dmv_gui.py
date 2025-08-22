"""
Simple Drag-and-Drop GUI for DMV Data Converter
"""
import os
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
from typing import List, Optional
import sys

# Import our converter
try:
    from dmv_converter.converter import DMVDataConverter
except ImportError as e:
    print(f"Error importing DMVDataConverter: {e}")
    print("Make sure you're running from the project root directory")
    input("Press Enter to exit...")
    sys.exit(1)

class DMVGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("DMV Data Converter")
        self.root.geometry("600x400")
        
        # Configure grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(1, weight=1)
        
        # Output format
        self.output_format = tk.StringVar(value="json")
        
        self.setup_ui()
        
    def setup_ui(self):
        # Header
        header = ttk.Label(
            self.root, 
            text="DMV Data Converter", 
            font=("Arial", 16, "bold")
        )
        header.grid(row=0, column=0, pady=10, sticky="n")
        
        # Drop zone
        self.drop_frame = ttk.LabelFrame(self.root, text="Drop Files Here")
        self.drop_frame.grid(row=1, column=0, padx=10, pady=5, sticky="nsew")
        self.drop_frame.columnconfigure(0, weight=1)
        self.drop_frame.rowconfigure(0, weight=1)
        
        self.drop_label = ttk.Label(
            self.drop_frame, 
            text="Drag & Drop files here\nor click to select files",
            font=("Arial", 12),
            wraplength=400
        )
        self.drop_label.grid(row=0, column=0, padx=20, pady=50, sticky="nsew")
        
        # Output format selection
        format_frame = ttk.LabelFrame(self.root, text="Output Format")
        format_frame.grid(row=2, column=0, padx=10, pady=5, sticky="ew")
        
        ttk.Radiobutton(
            format_frame, 
            text="JSON", 
            variable=self.output_format, 
            value="json"
        ).pack(side="left", padx=10, pady=5)
        
        ttk.Radiobutton(
            format_frame, 
            text="CSV", 
            variable=self.output_format, 
            value="csv"
        ).pack(side="left", padx=10, pady=5)
        
        # Output directory
        output_frame = ttk.Frame(self.root)
        output_frame.grid(row=3, column=0, padx=10, pady=5, sticky="ew")
        
        ttk.Label(output_frame, text="Output Directory:").pack(side="left")
        
        self.output_dir = tk.StringVar(value=str(Path.cwd() / "output"))
        
        output_entry = ttk.Entry(output_frame, textvariable=self.output_dir, width=40)
        output_entry.pack(side="left", padx=5, fill="x", expand=True)
        
        ttk.Button(
            output_frame, 
            text="Browse...", 
            command=self.select_output_dir
        ).pack(side="left")
        
        # Convert button
        ttk.Button(
            self.root, 
            text="Convert Files", 
            command=self.convert_files,
            style="Accent.TButton"
        ).grid(row=4, column=0, pady=10)
        
        # Status bar
        self.status = ttk.Label(
            self.root, 
            text="Ready", 
            relief="sunken", 
            anchor="w"
        )
        self.status.grid(row=5, column=0, sticky="ew", padx=10, pady=5)
        
        # Configure drag and drop simulation
        self.drop_frame.bind("<Button-1>", self.browse_files)
        self.drop_frame.bind("<Enter>", self.on_enter)
        self.drop_frame.bind("<Leave>", self.on_leave)
        
        # Make the drop zone more visible
        self.drop_frame.configure(style="Droppable.TLabelframe")
        
        # Add a button for file selection
        self.browse_btn = ttk.Button(
            self.drop_frame,
            text="Browse Files",
            command=self.browse_files,
            style="Accent.TButton"
        )
        self.browse_btn.place(relx=0.5, rely=0.6, anchor="center")
        
        # List to store dragged files
        self.dragged_files = []
        
        # Create output directory if it doesn't exist
        output_dir = Path(self.output_dir.get())
        output_dir.mkdir(exist_ok=True, parents=True)
        
        # Add a test file button for quick testing
        if (Path(__file__).parent / "samples").exists():
            test_btn = ttk.Button(
                self.root,
                text="Test with Sample File",
                command=self.use_sample_file,
                style="Accent.TButton"
            )
            test_btn.grid(row=6, column=0, pady=10)
    
    def use_sample_file(self):
        """Use the sample file for testing."""
        sample_file = Path(__file__).parent / "samples" / "sample_drivers_license.pdf"
        if sample_file.exists():
            self.dragged_files = [str(sample_file)]
            self.update_file_list()
            self.status.config(text="Sample file loaded. Click 'Convert Files' to test.")
        else:
            self.status.config(text="Sample file not found. Please select files manually.")
    
    def on_enter(self, event):
        self.drop_frame.configure(style="Droppable.TLabelframe")
    
    def on_leave(self, event):
        self.drop_frame.configure(style="TLabelframe")
    
    def on_drag_enter(self, event):
        # This is a placeholder for when we add proper drag and drop
        pass
    
    def on_drop(self, event):
        # This is a placeholder for when we add proper drag and drop
        self.drop_frame.configure(style="TLabelframe")
        self.status.config(text="Drag and drop is not available. Please use the 'Browse Files' button.")
    
    def browse_files(self, event=None):
        files = filedialog.askopenfilenames(
            title="Select files to convert",
            filetypes=[
                ("Supported files", "*.pdf *.txt"),
                ("PDF files", "*.pdf"),
                ("Text files", "*.txt"),
                ("All files", "*.*")
            ]
        )
        
        if files:
            self.dragged_files = list(files)
            self.update_file_list()
    
    def update_file_list(self):
        if not self.dragged_files:
            return
            
        file_list = "\n".join([f"• {os.path.basename(f)}" for f in self.dragged_files[:3]])
        if len(self.dragged_files) > 3:
            file_list += "\n• ... and {} more".format(len(self.dragged_files) - 3)
        self.drop_label.config(text=f"Files ready to convert:\n{file_list}")
        self.status.config(text=f"Ready to convert {len(self.dragged_files)} files")
    
    def select_output_dir(self):
        directory = filedialog.askdirectory(initialdir=self.output_dir.get())
        if directory:
            self.output_dir.set(directory)
    
    def convert_files(self):
        if not self.dragged_files:
            messagebox.showwarning("No Files", "Please select files to convert first.")
            return
        
        output_dir = Path(self.output_dir.get())
        output_dir.mkdir(exist_ok=True)
        
        converter = DMVDataConverter(output_dir=output_dir)
        success_count = 0
        
        self.status.config(text="Converting files...")
        self.root.update()
        
        for file_path in self.dragged_files:
            try:
                # Convert to JSON first
                result = converter.convert_file_to_json(file_path)
                
                if result:
                    # Determine output filename
                    output_file = output_dir / f"{Path(file_path).stem}.{self.output_format.get()}"
                    
                    if self.output_format.get() == "json":
                        # Save as JSON
                        with open(output_file, 'w', encoding='utf-8') as f:
                            import json
                            json.dump(result, f, indent=2, ensure_ascii=False)
                    else:
                        # Convert to CSV (simplified)
                        import csv
                        with open(output_file, 'w', newline='', encoding='utf-8') as f:
                            writer = csv.writer(f)
                            # Write header
                            writer.writerow(['Field', 'Value'])
                            # Flatten the JSON structure
                            for key, value in result['metadata'].items():
                                writer.writerow([f'metadata.{key}', str(value)])
                            # Add content as a single field
                            writer.writerow(['content.text', result['content']['text']])
                    
                    success_count += 1
                
            except Exception as e:
                print(f"Error converting {file_path}: {e}")
        
        self.status.config(text=f"Conversion complete. Successfully converted {success_count} of {len(self.dragged_files)} files.")
        messagebox.showinfo(
            "Conversion Complete",
            f"Successfully converted {success_count} of {len(self.dragged_files)} files.\n\n"
            f"Output saved to: {output_dir}"
        )
        
        # Reset the UI
        self.dragged_files = []
        self.drop_label.config(text="Drag & Drop files here\nor click to select files")

if __name__ == "__main__":
    root = tk.Tk()
    
    # Set a modern theme if available
    try:
        from ttkthemes import ThemedTk
        root = ThemedTk(theme="arc")
    except ImportError:
        pass  # Use default Tkinter theme
    
    # Configure styles
    style = ttk.Style()
    style.configure("Droppable.TLabelframe", background="#f0f8ff")
    style.configure("Accent.TButton", font=("Arial", 10, "bold"))
    
    app = DMVGUI(root)
    root.mainloop()

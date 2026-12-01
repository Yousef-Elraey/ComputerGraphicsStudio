import tkinter as tk


class MainWindow:

    def __init__(self):
        self.root = tk.Tk()

        self.root.title("Computer Graphics Studio")
        self.root.geometry("1200x750")
        self.root.minsize(900, 600)

        self.root.configure(bg="#1E1F22")

        self.root.columnconfigure(1, weight=1)
        self.root.rowconfigure(1, weight=1)

        self.top_bar = tk.Frame(self.root, bg="#2B2D31", height=55)
        self.top_bar.grid(row=0, column=0, columnspan=3, sticky="ew")

        self.title_label = tk.Label(
            self.top_bar,
            text="CG  /  STUDIO",
            bg="#2B2D31",
            fg="#FFFFFF",
            font=("Segoe UI", 15, "bold")
        )

        self.title_label.pack(side="left", padx=20, pady=10)

        self.subtitle_label = tk.Label(
            self.top_bar,
            text="2D GRAPHICS EDITOR",
            bg="#2B2D31",
            fg="#8B8D95",
            font=("Segoe UI", 9)
        )

        self.subtitle_label.pack(side="left", padx=5)

        self.tools_panel = tk.Frame(self.root, bg="#2B2D31", width=200)
        self.tools_panel.grid(row=1, column=0, sticky="ns")

        self.tools_title = tk.Label(
            self.tools_panel,
            text="DRAWING TOOLS",
            bg="#2B2D31",
            fg="#8B8D95",
            font=("Segoe UI", 10, "bold")
        )

        self.tools_title.pack(anchor="w", padx=15, pady=(20, 10))

        self.selected_tool = tk.StringVar(value="Select")

        tools = [
            "Select",
            "DDA Line",
            "Bresenham Line",
            "Circle",
            "Ellipse",
            "Hermite Curve",
            "Polygon Fill"
        ]

        for tool in tools:
            button = tk.Button(
                self.tools_panel,
                text=tool,
                bg="#34363D",
                fg="#E0E0E0",
                activebackground="#454953",
                activeforeground="white",
                relief="flat",
                anchor="w",
                padx=15,
                pady=8,
                command=lambda selected=tool: self.select_tool(selected)
            )

            button.pack(fill="x", padx=10, pady=3)

        self.canvas_frame = tk.Frame(self.root, bg="#1E1F22")
        self.canvas_frame.grid(row=1, column=1, sticky="nsew")

        self.canvas = tk.Canvas(
            self.canvas_frame,
            bg="#18191D",
            highlightthickness=0
        )

        self.canvas.pack(fill="both", expand=True, padx=10, pady=10)

        self.canvas.bind("<Motion>", self.update_coordinates)

        self.canvas.bind("<Button-1>", self.handle_canvas_click)

        self.properties_panel = tk.Frame(self.root, bg="#2B2D31", width=240)
        self.properties_panel.grid(row=1, column=2, sticky="ns")

        self.properties_title = tk.Label(
            self.properties_panel,
            text="PROPERTIES",
            bg="#2B2D31",
            fg="#8B8D95",
            font=("Segoe UI", 10, "bold")
        )

        self.properties_title.pack(anchor="w", padx=15, pady=(20, 10))

        self.object_info_title = tk.Label(
            self.properties_panel,
            text="OBJECT INFO",
            bg="#2B2D31",
            fg="#8B8D95",
            font=("Segoe UI", 9, "bold")
        )

        self.object_info_title.pack(anchor="w", padx=15, pady=(15, 8))

        self.object_type_label = tk.Label(
            self.properties_panel,
            text="Type: None",
            bg="#2B2D31",
            fg="#D0D0D0",
            font=("Segoe UI", 10)
        )

        self.object_type_label.pack(anchor="w", padx=15, pady=5)

        self.object_position_label = tk.Label(
            self.properties_panel,
            text="Position: —",
            bg="#2B2D31",
            fg="#D0D0D0",
            font=("Segoe UI", 10)
        )

        self.object_position_label.pack(anchor="w", padx=15, pady=5)

        self.object_size_label = tk.Label(
            self.properties_panel,
            text="Dimensions: —",
            bg="#2B2D31",
            fg="#D0D0D0",
            font=("Segoe UI", 10)
        )

        self.object_size_label.pack(anchor="w", padx=15, pady=5)

        self.status_bar = tk.Frame(self.root, bg="#2B2D31", height=25)
        self.status_bar.grid(row=2, column=0, columnspan=3, sticky="ew")

        self.status_label = tk.Label(
            self.status_bar,
            text="Active Tool: Select",
            bg="#2B2D31",
            fg="#A0A2AA",
            font=("Segoe UI", 9)
        )

        self.status_label.pack(side="left", padx=12)

        self.coordinates_label = tk.Label(
            self.status_bar,
            text="X: 0  |  Y: 0",
            bg="#2B2D31",
            fg="#A0A2AA",
            font=("Segoe UI", 9)
        )

        self.coordinates_label.pack(side="right", padx=12)

        self.clear_button = tk.Button(
            self.top_bar,
            text="Clear Canvas",
            bg="#3A3C42",
            fg="white",
            activebackground="#50535B",
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=5,
            command=self.clear_canvas
        )

        self.clear_button.pack(side="right", padx=15)

    def run(self):
        self.root.mainloop()

    def clear_canvas(self):
        self.canvas.delete("all")

    def select_tool(self, tool):
        self.selected_tool.set(tool)
        self.status_label.config(text=f"Active Tool: {tool}")

    def update_coordinates(self, event):
        self.coordinates_label.config(
            text=f"X: {event.x}  |  Y: {event.y}"
        )

    def handle_canvas_click(self, event):
        print(f"Canvas clicked at ({event.x}, {event.y})")
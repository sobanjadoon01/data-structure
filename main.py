
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

from data_structures import Wardrobe


class OutfitlyApp:

    def __init__(self, root):

        self.root = root
        self.root.title("Outfitly - Smart Wardrobe Organizer")
        self.root.geometry("1000x650")
        self.root.configure(bg="#f4f0ed")

        self.wardrobe = Wardrobe()

        self.create_gui()

    def create_gui(self):

        # Heading
        tk.Label(
            self.root,
            text="OUTFITLY",
            font=("Arial", 28, "bold"),
            bg="#f4f0ed",
            fg="#65483e"
        ).pack(pady=(15, 2))

        tk.Label(
            self.root,
            text="Your Smart Wardrobe Organizer",
            font=("Arial", 12),
            bg="#f4f0ed",
            fg="#765548"
        ).pack(pady=5)

        # Input Form
        form = tk.Frame(
            self.root,
            bg="white",
            padx=15,
            pady=20
        )

        form.pack(fill="x", padx=25, pady=15)

        self.name = self.create_input(
            form, "Clothing Name", 0
        )

        self.category = self.create_input(
            form, "Category", 1
        )

        self.color = self.create_input(
            form, "Color", 2
        )

        self.occasion = self.create_input(
            form, "Occasion", 3
        )

        tk.Button(
            form,
            text="Add Clothes",
            command=self.add_clothes,
            bg="#765548",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=12,
            pady=7
        ).grid(row=2, column=4, padx=10)

        # Clothes Table
        columns = (
            "Name",
            "Category",
            "Color",
            "Occasion"
        )

        self.table = ttk.Treeview(
            self.root,
            columns=columns,
            show="headings",
            height=13
        )

        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(
                col,
                width=200,
                anchor="center"
            )

        self.table.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=10
        )

        # Buttons
        buttons = tk.Frame(
            self.root,
            bg="#f4f0ed"
        )

        buttons.pack(pady=10)

        actions = [
            ("Show All", self.refresh),
            ("Search", self.search),
            ("Sort", self.sort),
            ("Delete", self.delete),
            ("Undo", self.undo),
            ("Suggest Outfit", self.suggest),
            ("Process Queue", self.process_queue)
        ]

        for label, action in actions:

            tk.Button(
                buttons,
                text=label,
                command=action,
                bg="#765548",
                fg="white",
                padx=9,
                pady=7
            ).pack(side="left", padx=4)

        # Status
        self.status = tk.Label(
            self.root,
            text="Welcome to Outfitly!",
            font=("Arial", 10),
            bg="#f4f0ed",
            fg="#65483e"
        )

        self.status.pack(pady=8)

    # Input fields
    def create_input(self, parent, label, column):

        tk.Label(
            parent,
            text=label,
            bg="white",
            font=("Arial", 10)
        ).grid(row=0, column=column, padx=5)

        if label == "Category":

            entry = ttk.Combobox(
                parent,
                values=[
                    "Shirt",
                    "Dress",
                    "Trouser",
                    "Shoes",
                    "Hijab",
                    "Jacket",
                    "Other"
                ],
                width=15
            )

        elif label == "Occasion":

            entry = ttk.Combobox(
                parent,
                values=[
                    "Casual",
                    "University",
                    "Party",
                    "Formal",
                    "Wedding"
                ],
                width=15
            )

        else:

            entry = tk.Entry(
                parent,
                width=17
            )

        entry.grid(
            row=1,
            column=column,
            padx=5,
            pady=5
        )

        return entry

    # Add Clothes
    def add_clothes(self):

        item = {
            "name": self.name.get().strip(),
            "category": self.category.get().strip(),
            "color": self.color.get().strip(),
            "occasion": self.occasion.get().strip()
        }

        if not all(item.values()):

            messagebox.showwarning(
                "Warning",
                "Please fill all fields!"
            )

            return

        self.wardrobe.add_clothes(item)

        self.refresh()

        self.name.delete(0, tk.END)
        self.category.set("")
        self.color.delete(0, tk.END)
        self.occasion.set("")

        messagebox.showinfo(
            "Success",
            "Clothes added successfully!"
        )

    # Display Clothes
    def refresh(self):

        for row in self.table.get_children():
            self.table.delete(row)

        for item in self.wardrobe.clothes:

            self.table.insert(
                "",
                tk.END,
                values=(
                    item["name"],
                    item["category"],
                    item["color"],
                    item["occasion"]
                )
            )

        self.status.config(
            text=f"Total Clothes: {len(self.wardrobe.clothes)}"
        )

    # Search
    def search(self):

        keyword = simpledialog.askstring(
            "Search Clothes",
            "Enter clothing name:"
        )

        if keyword is None:
            return

        results = self.wardrobe.search(keyword)

        self.display_results(results)

        self.status.config(
            text=f"Search Results: {len(results)}"
        )

    # Display Search Results
    def display_results(self, results):

        for row in self.table.get_children():
            self.table.delete(row)

        for item in results:

            self.table.insert(
                "",
                tk.END,
                values=(
                    item["name"],
                    item["category"],
                    item["color"],
                    item["occasion"]
                )
            )

    # Sorting
    def sort(self):

        self.wardrobe.sort_clothes()
        self.refresh()

        messagebox.showinfo(
            "Sorting",
            "Clothes sorted alphabetically!"
        )

    # Delete
    def delete(self):

        selected = self.table.selection()

        if not selected:

            messagebox.showwarning(
                "Warning",
                "Please select an item first!"
            )

            return

        name = self.table.item(
            selected[0]
        )["values"][0]

        if self.wardrobe.delete_clothes(name):

            self.refresh()

            messagebox.showinfo(
                "Delete",
                "Clothes deleted successfully!"
            )

        else:

            messagebox.showerror(
                "Error",
                "Item not found!"
            )

    # Undo
    def undo(self):

        if self.wardrobe.undo():

            self.refresh()

            messagebox.showinfo(
                "Undo",
                "Previous operation restored!"
            )

        else:

            messagebox.showinfo(
                "Undo",
                "Nothing to undo!"
            )

    # Suggest Outfit
    def suggest(self):

        occasion = self.occasion.get().strip()

        if not occasion:

            occasion = simpledialog.askstring(
                "Outfit Suggestion",
                "Enter occasion:"
            )

        if occasion:

            self.wardrobe.add_outfit_request(
                occasion
            )

            messagebox.showinfo(
                "Queue",
                "Outfit request added to queue!"
            )

    # Process Queue
    def process_queue(self):

        occasion = self.wardrobe.process_outfit_request()

        if occasion is None:

            messagebox.showinfo(
                "Queue",
                "Queue is empty!"
            )

            return

        results = self.wardrobe.suggest_outfit(
            occasion
        )

        if results:

            names = "\n".join(
                f'{item["name"]} - {item["color"]}'
                for item in results
            )

            messagebox.showinfo(
                "Outfit Suggestions",
                f"Suggested clothes for {occasion}:\n\n{names}"
            )

        else:

            messagebox.showinfo(
                "No Match",
                "No matching clothes found!"
            )


# Run Application
if __name__ == "__main__":

    root = tk.Tk()

    app = OutfitlyApp(root)

    root.mainloop()

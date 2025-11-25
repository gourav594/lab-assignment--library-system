from book import BookItem

class LibrarySystem:
    def __init__(self, txt_file="library_data.txt"):
        self.txt_file = txt_file
        self.records = []
        self.read_file()

    def read_file(self):
        try:
            with open(self.txt_file, "r") as f:
                lines = f.readlines()
                for ln in lines:
                    if ln.strip():
                        self.records.append(BookItem.from_line(ln))
        except FileNotFoundError:
            open(self.txt_file, "w").close()

    def write_file(self):
        with open(self.txt_file, "w") as f:
            for item in self.records:
                f.write(item.to_line() + "\n")

    def insert_book(self, book_obj):
        self.records.append(book_obj)
        self.write_file()

    def find_title(self, title_txt):
        return [b for b in self.records if title_txt.lower() in b.name.lower()]

    def find_code(self, code_txt):
        for b in self.records:
            if b.code == code_txt:
                return b
        return None

    def show_all(self):
        print("\n--- Library Collection ---")
        for b in self.records:
            print(f"{b.name} | {b.writer} | {b.code} | {b.state}")

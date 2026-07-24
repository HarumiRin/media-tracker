from pathlib import Path
import json
import sys


DEFAULT_MEDIA = {
    "mangas": []
}

VALID_STATUS = (
    "plan_to_read",
    "reading",
    "completed",
)

COMMAND_ARGUMENT_TYPES = {
    "add": ("text",),
    "remove": ("number",),
    "edit": ("number",),
    "list": (),
    "status": ("number", "status"),
}


class Manga:

    def __init__(self, title):
        self.title = title 
        self.current_chapter = 0
        self.total_chapters = 0
        self.status = "plan_to_read"


    def to_dict(self):
        return {
            "title": self.title,
            "current_chapter": self.current_chapter,
            "total_chapters": self.total_chapters,
            "status": self.status
        }
    
    def from_dict(data):
        manga = Manga(data["title"])

        manga.current_chapter = data["current_chapter"]
        manga.total_chapters = data["total_chapters"]
        manga.status = data["status"]

        return manga

def get_cli_args():
    if len(sys.argv) < 2:
        print(
    "Usage:\n"
    "  python media_tracker.py list\n"
    "  python media_tracker.py add \"Title\"\n"
    "  python media_tracker.py remove 1\n"
    "  python media_tracker.py edit 1\n"
    "  python media_tracker.py status 1 completed")
        sys.exit(1)

    command = sys.argv[1]

    if command not in COMMAND_ARGUMENT_TYPES:
        print(f"Error: '{command}' is not a known command")
        sys.exit(1)

    argument = None
    new_status = None

    if COMMAND_ARGUMENT_TYPES[command]:

        if len(sys.argv) < 3:
            print(f"Error: '{command}' requires an argument")
            sys.exit(1)

        argument = sys.argv[2]

        if "status" in COMMAND_ARGUMENT_TYPES[command]:
            if len(sys.argv) < 4:
                print("Error: Missing status.")
                sys.exit(1)

            new_status = sys.argv[3]

            if new_status not in VALID_STATUS:
                print("Invalid status.")
                sys.exit(1)

        if "number" in COMMAND_ARGUMENT_TYPES[command]:
            try:
                argument = int(argument)
            except ValueError:
                print(f"Error: '{command}' requires a numeric argument.")    
                sys.exit(1)

    return command, argument, new_status


def load_mangas():
    data_file = Path("media_tracker.json")
    mangas = []

    if not data_file.exists():
        with data_file.open('w', encoding="utf-8") as file:
            json.dump(DEFAULT_MEDIA, file)

    with data_file.open('r', encoding="utf-8") as file:
        data = json.load(file)
    

    for manga_data in data["mangas"]:
        manga = Manga.from_dict(manga_data)
        mangas.append(manga)

    return mangas
    
def save_mangas(mangas):
    data_file = Path("media_tracker.json")
    manga_dict = []

    for manga in mangas:
        manga_to_dict = manga.to_dict()
        manga_dict.append(manga_to_dict)

    data = {
        "mangas": manga_dict
    }
    
    with data_file.open('w', encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def list_mangas():
    mangas = load_mangas()

    for index, manga in enumerate(mangas, start = 1):
        print(f"{index}. {manga.title}")


def add_manga(argument):
    mangas = load_mangas()
    new_manga = Manga(argument)

    mangas.append(new_manga)

    save_mangas(mangas)
    print("Manga added successfully.")

def remove_manga(argument):
    mangas = load_mangas()
    manga_index = argument - 1

    if manga_index < 0 or manga_index >= len(mangas):
        print(f"Error: Manga number '{argument}' does not exist.")
        sys.exit(1)

    removed_manga = mangas.pop(manga_index)

    save_mangas(mangas)
    print(f"Manga '{removed_manga.title}' removed successfully.")

def edit_manga(argument):
    mangas = load_mangas()
    manga_index = argument - 1

    if manga_index < 0 or manga_index >= len(mangas):
        print(f"Error: Manga number '{argument}' does not exist.")
        sys.exit(1)

    manga = mangas[manga_index]

    new_title = input(f"New title ({manga.title}): ").strip()

    if new_title != "":
        manga.title = new_title

    new_current = input(f"Current chapter ({manga.current_chapter}): ").strip()

    if new_current != "":
        try:
            manga.current_chapter = int(new_current)
        except ValueError:
            print("Current chapter must be a number.")
            return

    new_total = input(f"Total chapters ({manga.total_chapters}): ").strip()

    if new_total != "":
        try:
            manga.total_chapters = int(new_total)
        except ValueError:
            print("Total chapters must be a number.")
            return

    new_status = input(f"Status (plan_to_read / reading / completed): ").strip()

    if new_status != "":
        if new_status not in VALID_STATUS:
            print("Invalid status.")
            return
        
        manga.status = new_status

    save_mangas(mangas)
    print("Manga updated successfully.")

def change_status(argument, new_status):
    mangas = load_mangas()
    manga_index = argument - 1

    if manga_index < 0 or manga_index >= len(mangas):
        print(f"Error: Manga number '{argument}' does not exist.")
        sys.exit(1)

    manga = mangas[manga_index]

    if new_status != "":
        if new_status not in VALID_STATUS:
            print("Invalid status.")
            return
        
        manga.status = new_status

    save_mangas(mangas)
    print(f"Manga '{manga.title}' status changed to '{new_status}'.")



def main():
    command, argument, new_status = get_cli_args()

    if command == "list":
        list_mangas()

    elif command == "add":
        add_manga(argument)

    elif command == "remove":
        remove_manga(argument)

    elif command == "edit":
        edit_manga(argument)

    elif command == "status":
        change_status(argument, new_status)

if __name__ == "__main__":
    main()
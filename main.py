import os
from tabulate import tabulate

from login import login
from mp3_scanner import i18n
from mp3_scanner.i18n import _
from mp3_scanner.scanner import scan_folder
from mp3_scanner.storage import save_to_json
from mp3_scanner.playlist import create_m3u



def show_menu(title, options, exit_key="menu_exit"):
    """Print a menu as a single tabulate table."""
    rows = [[i + 1, _(key)] for i, key in enumerate(options)]
    rows.append([0, _(exit_key)])
    table = tabulate(
        rows,
        headers=[_("menu_col_num"), _("menu_col_item")],
        tablefmt="rounded_grid",
    )
    print(f"\n{title}\n{table}")


def show_form(rows):
    """Print a list of rows as a single rounded table."""
    print("\n" + tabulate(rows, tablefmt="rounded_grid"))


def ask(prompt="> "):
    """Read a single input line and return it stripped."""
    return input(prompt).strip()


def choose_language():
    """Show the language submenu and apply the choice."""
    options = ["menu_en", "menu_uk"]
    show_menu(_("choose_language"), options, exit_key="menu_back")
    choice = ask()
    if choice == "1":
        i18n.set_lang("en")
    elif choice == "2":
        i18n.set_lang("uk")


def scan_and_show():
    """Ask for a folder, scan it, save results, and print a table."""
    while True:
        folder = ask(_("enter_folder"))
        if os.path.isdir(folder):
            break
        print(_("folder_not_found"))

    print(_("scan_in_progress"))
    my_tracks = scan_folder(folder)

    if not my_tracks:
        print(_("mp3_not_found"))
        return

    print(_("found_tracks", count=len(my_tracks)))
    save_to_json(my_tracks)
    create_m3u(my_tracks)

    keys = list(my_tracks[0].keys())
    headers = [_("header_" + k) for k in keys]
    rows = [[track[k] for k in keys] for track in my_tracks]
    print(tabulate(rows, headers=headers, tablefmt="rounded_grid"))


def login_form():
    """Show the sign-in menu and ask for credentials.

    Returns True if the user signed in successfully, False if the
    user chose to exit.
    """
    while True:
        show_menu(_("login_title"), ["menu_login"], exit_key="menu_exit")
        choice = ask()

        if choice == "1":
            show_form([
                [_("login_prompt").rstrip(": "), "—"],
                [_("password_prompt").rstrip(": "), "—"],
            ])
            user_name = ask(_("login_prompt"))
            password = ask(_("password_prompt"))

            ok = login(user_name, password)
            show_form([
                [_("login_prompt").rstrip(": "), user_name],
                [_("password_prompt").rstrip(": "), "*" * len(password)],
                [_("form_status"), _("login_ok") if ok else _("login_failed")],
            ])
            if ok:
                return True
        elif choice == "0":
            return False
        else:
            print(_("menu_invalid"))


def main_menu():
    """Main menu loop."""
    options = ["menu_continue", "menu_change_lang"]
    while True:
        show_menu(_("menu_title"), options)
        choice = ask()

        if choice == "1":
            scan_and_show()
        elif choice == "2":
            choose_language()
        elif choice == "0":
            print(_("menu_bye"))
            break
        else:
            print(_("menu_invalid"))


def main():
    """Entry point. Starts in English by default."""
    i18n.init("en")
    choose_language()
    if not login_form():
        return
    main_menu()


if __name__ == "__main__":
    main()
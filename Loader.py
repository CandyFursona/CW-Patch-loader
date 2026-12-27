
import os
import sys
import time
import shutil
import zipfile
import urllib.request
from pathlib import Path


BEPI_URL = (
    "https://github.com/BepInEx/BepInEx/releases/download/"
    "v5.4.23.6/BepInEx_win_x64_5.4.23.6.zip"
)

MOD_URL = (
    "https://github.com/CandyFursona/Content-Warning-Patch/"
    "releases/download/V1/ModMenu.dll"
)


RESET = "\033[0m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
MAGENTA = "\033[95m"
BOLD = "\033[1m"


def enable_ansi():
    os.system("")


def banner():
    print(CYAN + BOLD + r"""
   ____            _            __        __
  / ___|___  _ __ | |_ ___ _ __ \ \      / /_ __
 | |   / _ \| '_ \| __/ _ \ '_ \ \ \ /\ / /| '_ \
 | |__| (_) | | | | ||  __/ | | | \ V  V / | | | |
  \____\___/|_| |_|\__\___|_| |_|  \_/\_/  |_| |_|

          DEVELOPED BY CANDYFOXOWO
                 Version 1.0
""" + RESET)


def log(message, color=CYAN):
    print(f"{color}[INFO]{RESET} {message}")


def success(message):
    print(f"{GREEN}[SUCCESS]{RESET} {message}")


def error(message):
    print(f"{RED}[ERROR]{RESET} {message}")


def progress_bar(blocks, block_size, total_size):
    if total_size <= 0:
        return

    downloaded = blocks * block_size
    percent = min(downloaded / total_size, 1.0)

    bar_length = 35
    filled = int(bar_length * percent)

    bar = "█" * filled + "░" * (bar_length - filled)

    print(
        f"\r{MAGENTA}[{bar}] "
        f"{percent * 100:6.2f}%{RESET}",
        end="",
        flush=True
    )


def download_file(url, destination, description):
    log(f"Скачивание: {description}")
    log(f"Источник: {url}", YELLOW)

    try:
        urllib.request.urlretrieve(
            url,
            destination,
            reporthook=progress_bar
        )

        print()
        success(f"{description} скачан!")

    except Exception as exc:
        print()
        raise RuntimeError(
            f"Ошибка скачивания {description}: {exc}"
        )


def get_install_directory():
    # Если программа собрана в EXE,
    # используем папку самого EXE.
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent

    return Path(__file__).resolve().parent


def safe_extract(zip_path, destination):
    destination = destination.resolve()

    with zipfile.ZipFile(zip_path, "r") as archive:
        for member in archive.infolist():
            target = (destination / member.filename).resolve()

            if os.path.commonpath(
                [str(destination), str(target)]
            ) != str(destination):
                raise RuntimeError(
                    "Архив содержит недопустимый путь!"
                )

        archive.extractall(destination)


def install():
    enable_ansi()
    os.system("cls" if os.name == "nt" else "clear")

    banner()

    base_dir = get_install_directory()

    print()
    log(f"Папка установки: {base_dir}", YELLOW)

    zip_path = base_dir / "BepInEx.zip"
    mod_path = base_dir / "ModMenu.dll"

    bep_folder = base_dir / "BepInEx"
    plugins_folder = bep_folder / "plugins"

    try:
        print()
        print(BOLD + CYAN + "[1/4] Установка BepInEx" + RESET)

        download_file(
            BEPI_URL,
            zip_path,
            "BepInEx 5.4.23.6"
        )

        print()
        print(BOLD + CYAN + "[2/4] Распаковка BepInEx" + RESET)

        log("Проверка архива...")

        if not zipfile.is_zipfile(zip_path):
            raise RuntimeError("Скачанный файл не является ZIP-архивом!")

        safe_extract(zip_path, base_dir)

        success("BepInEx успешно распакован!")

        zip_path.unlink(missing_ok=True)

        print()
        print(BOLD + CYAN + "[3/4] Установка ModMenu.dll" + RESET)

        plugins_folder.mkdir(
            parents=True,
            exist_ok=True
        )

        download_file(
            MOD_URL,
            mod_path,
            "ModMenu.dll"
        )

        shutil.copy2(
            mod_path,
            plugins_folder / "ModMenu.dll"
        )

        mod_path.unlink(missing_ok=True)

        success("ModMenu.dll установлен!")

        # STEP 4
        print()
        print(BOLD + CYAN + "[4/4] Проверка установки" + RESET)

        installed_dll = plugins_folder / "ModMenu.dll"

        if not bep_folder.is_dir():
            raise RuntimeError("Папка BepInEx не найдена!")

        if not installed_dll.is_file():
            raise RuntimeError("ModMenu.dll не найдена!")

        success("всё заебись")


        print(GREEN + BOLD + "          УСТАНОВКА ЗАВЕРШЕНА!")

        print() 

        print(f"{GREEN}[+] BepInEx установлен{RESET}")
        print(f"{GREEN}[+] ModMenu.dll установлен{RESET}")
        print(f"{GREEN}[+] Папка plugins создана{RESET}")

        print()
        print(YELLOW + "Путь установки:" + RESET)
        print(plugins_folder)

        print()
        print(RESET)

    except Exception as exc:
        print()
        error(str(exc))
        print(YELLOW + "Установка не завершена.")
        print("Проверьте подключение к интернету и права доступа." + RESET)

    input("\nНажмите Enter для выхода...")


if __name__ == "__main__":
    install()

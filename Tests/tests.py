import platform
import subprocess
import json
import sys
from typing import List


def run_process(args: List[str], working_dir: str) -> int:
    return subprocess.run(args=args, cwd=working_dir).returncode


if __name__ == '__main__':
    executable_path = "../assets/"
    working_dir = "../assets"

    if platform.system() == "Windows":
        if platform.machine().lower() in ("amd64", "x86_64"):
            executable_path += "Windows/LocalizationUtils.exe"
        else:
            executable_path += "WindowsARM/LocalizationUtils.exe"
    elif platform.system() == "Linux":
        if platform.machine().lower() in ("amd64", "x86_64"):
            executable_path += "Linux/LocalizationUtils"
        else:
            executable_path += "LinuxARM/LocalizationUtils"

    print(f"Running: {executable_path}")

    run_process([executable_path, ".", "generate"], working_dir)

    with open(f"{working_dir}/localization_utils_settings.json", "r") as file:
        settings = json.load(file)

    settings["otherLanguages"] = ["ru"]

    with open(f"{working_dir}/localization_utils_settings.json", "w") as file:
        file.write(json.dumps(settings))

    run_process([executable_path, ".", "generate"], working_dir)

    en = {
        "first": "First",
        "second": "Second"
    }

    with open(f"{working_dir}/localization/localization_en.json", "w") as file:
        file.write(json.dumps(en))

    run_process([executable_path, ".", "generate"], working_dir)

    with open(f"{working_dir}/localization/localization_ru.json", "r") as file:
        ru = json.load(file)

    ru["first"] = "Первый"
    ru["second"] = "Второй"

    with open(f"{working_dir}/localization/localization_ru.json", "w", encoding="utf-8") as file:
        file.write(json.dumps(ru, ensure_ascii=False))

    run_process([executable_path, ".", "generate"], working_dir)

    if sys.argv[1] == "Release":
        run_process([executable_path, ".", "release_build", "../Tests/build/bin"], working_dir)
    else:
        run_process([executable_path, ".", "debug_build", "../Tests/build/bin"], working_dir)

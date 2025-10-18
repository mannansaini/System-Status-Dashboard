import platform
import psutil


def dashboard():
    windows_logo = [
        "      ██████   ██████",
        "      ██████   ██████",
        "      ██████   ██████",
        "                    ",
        "      ██████   ██████",
        "      ██████   ██████",
        "      ██████   ██████"
    ]

    linux_logo = [
        "       ▄▄▄▄▄▄▄▄▄▄▄",
        "     ▄█░░░░░░░░░░░█▄",
        "    █░░█░░░░░░░░░█░░█",
        "    █░░░▀█▀█▀█▀█▀░░░█",
        "    █░░░░░░░░░░░░░░░█",
        "     ▀█▄▄▄▄▄▄▄▄▄█▀",
        "          ███"
    ]
    
    print("     ===========================")
    print("     Note: Logos are for illustration only \n and not affiliated with Windows or Linux.")
    print("""
    ===========================
    ===========================
       SYSTEM STATUS DASHBOARD
    ===========================
    """)

    system_name = platform.system()

    if system_name == "Windows":
        fields = [
            "",
            f"OS:        {system_name}",
            f"Version:   {platform.version()}",
            f"CPU usage: {psutil.cpu_percent()}%",
            f"Memory:    {psutil.virtual_memory().percent}%",
            f"Edition:   {platform.win32_ver()[0]}",
            "",
            ""
        ]
        logo = windows_logo

    elif system_name == "Linux":
        fields = [
            "",
            f"Platform:  {platform.platform()}",
            f"CPU usage: {psutil.cpu_percent()}%",
            f"Memory:    {psutil.virtual_memory().percent}%",
            "",
            "",
            "",
            ""
        ]
        logo = linux_logo

    else:
        fields = [
            f"OS:        {system_name}",
            f"Info:      Not Supported.",
            "",
            "",
            "",
            "",
            "",
            ""
        ]
        logo = [""] * 8

    # Print fields and logo side by side
    for i, field in enumerate(fields):
        logo_line = logo[i] if i < len(logo) else ""
        print(f"{field:<40}{logo_line}")

    print("===========================")


if __name__ == "__main__":
    dashboard()

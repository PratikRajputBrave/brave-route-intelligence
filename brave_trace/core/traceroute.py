import platform
import subprocess


def traceroute(target: str) -> str:
    """
    Runs traceroute on Windows or Linux/macOS
    and returns the raw output.
    """

    system = platform.system()

    if system == "Windows":
        command = ["tracert", "-d", target]
    else:
        command = ["traceroute", "-n", target]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True
    )

    return result.stdout
    
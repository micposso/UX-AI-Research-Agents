"""Report tool placeholder
"""


def save_report(report_text, path):
    with open(path, "w", encoding="utf-8") as f:
        f.write(report_text)
    return path

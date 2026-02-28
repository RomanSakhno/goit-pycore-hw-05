# Завдання 3

import sys
from typing import List, Dict


def parse_log_line(line: str) -> dict:
    """
    Розбирає рядок логу на компоненти: дата, час, рівень, повідомлення.
    Очікується формат: "YYYY-MM-DD HH:MM:SS LEVEL Message"
    """
    parts = line.strip().split(maxsplit=3)
    if len(parts) < 4:
        return None  # або raise ValueError("Неправильний формат рядка")
    date, time, level, message = parts
    return {"date": date, "time": time, "level": level.upper(), "message": message}


def load_logs(file_path: str) -> List[dict]:
    """
    Завантажує лог-файл і повертає список рядків у вигляді словників.
    """
    logs = []
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                parsed = parse_log_line(line)
                if parsed:
                    logs.append(parsed)
    except FileNotFoundError:
        print(f"Помилка: файл {file_path} не знайдено.")
        sys.exit(1)
    except Exception as e:
        print(f"Помилка при читанні файлу: {e}")
        sys.exit(1)
    return logs


def filter_logs_by_level(logs: List[dict], level: str) -> List[dict]:
    """
    Фільтрує логи за рівнем логування.
    """
    level = level.upper()
    return [log for log in logs if log["level"] == level]


def count_logs_by_level(logs: List[dict]) -> Dict[str, int]:
    """
    Підраховує кількість записів для кожного рівня логування.
    """
    counts = {}
    for log in logs:
        counts[log["level"]] = counts.get(log["level"], 0) + 1
    return counts


def display_log_counts(counts: Dict[str, int]):
    """
    Виводить таблицю з кількістю записів за рівнями.
    """
    print(f"{'Рівень логування':<15} | {'Кількість':<8}")
    print(f"{'-'*15}-|{'-'*8}")
    for level in ["INFO", "DEBUG", "ERROR", "WARNING"]:
        print(f"{level:<15} | {counts.get(level,0):<8}")


def main():
    if len(sys.argv) < 2:
        print("Використання: python main.py <шлях_до_логфайлу> [рівень_логування]")
        sys.exit(1)

    log_file = sys.argv[1]
    level_filter = sys.argv[2] if len(sys.argv) > 2 else None

    logs = load_logs(log_file)
    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    if level_filter:
        filtered_logs = filter_logs_by_level(logs, level_filter)
        if filtered_logs:
            print(f"\nДеталі логів для рівня '{level_filter.upper()}':")
            for log in filtered_logs:
                print(f"{log['date']} {log['time']} - {log['message']}")


if __name__ == "__main__":
    main()
import sys
from typing import List, Dict


def parse_log_line(line: str) -> dict:
    """Парсить рядок логу у словник з ключами: date, time, level, message"""
    parts = line.strip().split(" ", 3)
    if len(parts) < 4:
        return None  # Пропустити некоректний рядок
    date, time, level, message = parts
    return {"date": date, "time": time, "level": level.upper(),
            "message": message}


def load_logs(file_path: str) -> List[dict]:
    """Завантажує лог-файл та повертає список словників"""
    logs = []
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                parsed = parse_log_line(line)
                if parsed:
                    logs.append(parsed)
    except FileNotFoundError:
        print(f"Файл не знайдено: {file_path}")
        return []
    except Exception as e:
        print(f"Помилка при читанні файлу: {e}")
        return []
    return logs


def count_logs_by_level(logs: List[dict]) -> Dict[str, int]:
    """Рахує кількість записів для кожного рівня логування"""
    counts = {}
    for log in logs:
        level = log["level"]
        counts[level] = counts.get(level, 0) + 1
    return counts


def display_log_counts(counts: Dict[str, int]):
    """Виводить статистику за рівнями логування у вигляді таблиці"""
    print("\nРівень логування | Кількість")
    print("-----------------|----------")
    for level in sorted(counts.keys()):
        print(f"{level:<17}| {counts[level]}")


def filter_logs_by_level(logs: List[dict], level: str) -> List[dict]:
    """Фільтрує лог-записи за вказаним рівнем"""
    return list(filter(lambda log: log["level"] == level.upper(), logs))


def display_logs(logs: List[dict], level: str):
    """Виводить всі лог-записи певного рівня"""
    print(f"\nДеталі логів для рівня '{level.upper()}':")
    for log in logs:
        print(f"{log['date']} {log['time']} - {log['message']}")


def main():
    if len(sys.argv) < 2:
        print("Використання: python main.py <шлях_до_файлу> "
              "[рівень_логування]")
        sys.exit(1)

    file_path = sys.argv[1]
    filter_level = sys.argv[2] if len(sys.argv) > 2 else None

    logs = load_logs(file_path)
    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    if filter_level:
        filtered = filter_logs_by_level(logs, filter_level)
        if filtered:
            display_logs(filtered, filter_level)
        else:
            print(f"\nНемає записів для рівня '{filter_level.upper()}'.")


if __name__ == "__main__":
    main()

import enum
import os
import datetime
from typing import Optional
import bisect
from dataclasses import dataclass, field
from pathlib import Path

def tostr(date: datetime.date) -> str:
    return date.isoformat()

def fromstr(date: str) -> datetime.date | None:
    if date == "None": return None
    return datetime.date.fromisoformat(date)

class Level(enum.Enum):
    Trace = 0,
    Debug = 1,
    Info = 2,
    Warning = 3,
    Error = 4,
    Critical = 5

@dataclass
class LogTable:
    root_dir: str
    max_file_size: int = 1024 * 1024

    def __post_init__(self):
        os.makedirs(self.root_dir, exist_ok=True)

    def _get_filename(self, date: datetime.date) -> str:
        """Возвращает путь к файлу для указанной даты"""
        return os.path.join(self.root_dir, f"{date.isoformat()}.log")

    def get_file(self, date: datetime.date, mode: str = 'a') -> Optional[open]:
        """Возвращает файловый объект для даты"""
        filename = self._get_filename(date)

        if mode in ('a', 'w') and os.path.exists(filename):
            if os.path.getsize(filename) > self.max_file_size:
                base, ext = os.path.splitext(filename)
                counter = 1
                while True:
                    new_filename = f"{base}_{counter}{ext}"
                    if not os.path.exists(new_filename):
                        filename = new_filename
                        break
                    counter += 1

        try:
            return open(filename, mode, encoding='utf-8')
        except Exception as e:
            print(f"File Error: {filename}: {e}")
            return None

    def write(self, date: datetime.date, message: str):
        """Записывает сообщение в лог дня"""
        with self.get_file(date, 'a') as f:
            if f:
                timestamp = datetime.datetime.now().isoformat(sep=' ', timespec='seconds')
                f.write(f"[{timestamp}] {message}\n")

    def read_day(self, date: datetime.date) -> list[str]:
        """Читает все записи за день"""
        entries = []
        base_name = date.isoformat()

        for filename in os.listdir(self.root_dir):
            if filename.startswith(base_name) and filename.endswith('.log'):
                try:
                    with open(os.path.join(self.root_dir, filename), 'r', encoding='utf-8') as f:
                        entries.extend(f.readlines())
                except:
                    pass

        return entries

    def read_range(self, start_date: datetime.date,
                   end_date: datetime.date) -> dict[datetime.date, list[str]]:
        """Читает записи за диапазон дат"""
        result = {}
        current = start_date

        while current <= end_date:
            entries = self.read_day(current)
            if entries:
                result[current] = entries
            current += datetime.timedelta(days=1)

        return result

    def get_dates(self) -> list[datetime.date]:
        """Возвращает список всех дат, для которых есть логи"""
        dates = []

        for filename in os.listdir(self.root_dir):
            if filename.endswith('.log'):
                date_str = filename.split('_')[0]
                try:
                    dates.append(datetime.date.fromisoformat(date_str))
                except ValueError:
                    continue

        return sorted(set(dates))

    def cleanup_old(self, days_to_keep: int = 30):
        """Удаляет старые логи"""
        cutoff_date = datetime.date.today() - datetime.timedelta(days=days_to_keep)

        for filename in os.listdir(self.root_dir):
            if filename.endswith('.log'):
                date_str = filename.split('_')[0]
                try:
                    file_date = datetime.date.fromisoformat(date_str)
                    if file_date < cutoff_date:
                        os.remove(os.path.join(self.root_dir, filename))
                except ValueError:
                    pass

    def stats(self) -> dict:
        """Статистика по логам"""
        dates = self.get_dates()
        total_files = 0
        total_size = 0

        for filename in os.listdir(self.root_dir):
            if filename.endswith('.log'):
                total_files += 1
                total_size += os.path.getsize(
                    os.path.join(self.root_dir, filename)
                )

        return {
            'total_days': len(dates),
            'total_files': total_files,
            'total_size_bytes': total_size,
            'oldest_date': min(dates) if dates else None,
            'newest_date': max(dates) if dates else None,
        }
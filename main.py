import argparse
import json
from typing import Iterable, Dict, Any, Tuple, List
from tabulate import tabulate
from dataclasses import dataclass


def take_cli_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--file', type=str, nargs="+", required=True, help='Path to log file')
    parser.add_argument('--report', type=str, help='Report name', default="average")
    parser.add_argument('--date', type=str, help='Date for filtration (YYYY-MM-DD)', default=None)
    arguments = parser.parse_args()
    return arguments


def read_file(paths: list[str]) -> Iterable[Dict[str, Any]]:
    missing = 0
    total = len(paths)

    for path in paths:
        try:
            with open(path, 'r', encoding='utf-8') as logs:
                for line in logs:
                    try:
                        data = json.loads(line)
                        yield data
                    except json.JSONDecodeError:
                        continue
        except FileNotFoundError:
            missing += 1
            print(f"Файл не найден и пропущен: {path}")
            continue
    if missing == total:
        raise FileNotFoundError("Нет доступных файлов для чтения")


def filter_by_date(records: Iterable[Dict[str, Any]], date: str) -> Iterable[Dict[str, Any]]:
    for record in records:
        timestamp = record.get('@timestamp')
        if timestamp is None:
            continue
        if isinstance(timestamp, str) and len(timestamp) >= 10 and timestamp[0:10] == date:
            yield record


@dataclass
class Stat:
    count: int = 0
    sum_response_time: float = 0.0

    @property
    def avg_response_time(self) -> float:
        return self.sum_response_time / self.count if self.count else 0.0


def find_statistics(records: Iterable[Dict[str, Any]]) -> Dict[str, Stat]:
    stats = {}
    for record in records:
        endpoint = record.get('url')
        response_time = record.get('response_time')

        if endpoint is None or response_time is None:
            continue

        try:
            response_time = float(response_time)
        except (TypeError, ValueError):
            continue

        stat = stats.get(endpoint)
        if stat is None:
            stat = Stat()
        stat.count += 1
        stat.sum_response_time += response_time
        stats[endpoint] = stat

    return stats


def make_table_rows(stats: Dict[str, Stat]) -> List[Tuple[str, int, float]]:
    rows = [(endpoint, s.count, round(s.avg_response_time, 3)) for endpoint, s in stats.items()]
    return rows


def print_table(stats: Dict[str, Stat]):
    rows = make_table_rows(stats)
    headers = ["handler", "total", "avg_response_time"]
    print(tabulate(rows, headers))


def main() -> int:
    args = take_cli_args()

    if args.report == "average":
        try:
            records = read_file(args.file)
            if args.date:
                records = filter_by_date(records, args.date)
            statistics = find_statistics(records)

        except FileNotFoundError:
            print(f"Файл не найден: {args.file}")
            return 2

        print_table(statistics)
        return 0

    print(f"Неизвестный тип отчета: {args.report}")
    return 1


if __name__ == "__main__":
    main()

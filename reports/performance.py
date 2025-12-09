from statistics import mean
from collections import defaultdict

from .base import Report


class PerformanceReport(Report):

    def generate(self, rows):
        perf_by_position = defaultdict(list)

        for row in rows:
            position = row.get("position")
            perf = row.get("performance")

            if position is None or perf is None:
                continue

            try:
                perf_value = float(perf)
            except ValueError:
                continue

            perf_by_position[position].append(perf_value)

        result = []
        for position, values in perf_by_position.items():
            result.append({
                "position": position,
                "performance": round(mean(values), 2),
            })

        result.sort(key=lambda x: x["performance"], reverse=True)
        return result

"""Small SVG chart renderer used by the reproducible report script."""

from __future__ import annotations

from html import escape
from pathlib import Path


BLUE = "#4d8eff"
CYAN = "#00bcd4"
INK = "#172033"
MUTED = "#6b7280"
GRID = "#e5e7eb"


def write_horizontal_bar_chart(
    data: list[tuple[str, int | float]],
    output_path: Path,
    title: str,
    width: int = 920,
    bar_height: int = 28,
) -> None:
    data = data[:12]
    left = 220
    top = 72
    gap = 14
    height = top + len(data) * (bar_height + gap) + 42
    max_value = max((value for _, value in data), default=1)
    plot_width = width - left - 90

    parts = [svg_header(width, height), title_text(title, width)]
    for idx, (label, value) in enumerate(data):
        y = top + idx * (bar_height + gap)
        bar_width = 0 if max_value == 0 else (float(value) / float(max_value)) * plot_width
        color = BLUE if idx % 2 == 0 else CYAN
        parts.append(f'<text x="24" y="{y + 19}" class="label">{escape(str(label))}</text>')
        parts.append(f'<rect x="{left}" y="{y}" width="{bar_width:.2f}" height="{bar_height}" rx="3" fill="{color}"/>')
        parts.append(f'<text x="{left + bar_width + 10:.2f}" y="{y + 19}" class="value">{value}</text>')
    parts.append(svg_footer())
    output_path.write_text("\n".join(parts), encoding="utf-8")


def write_line_chart(
    data: dict[int, int | float],
    output_path: Path,
    title: str,
    width: int = 920,
    height: int = 420,
) -> None:
    items = sorted(data.items())
    left, right, top, bottom = 70, 30, 72, 58
    plot_width = width - left - right
    plot_height = height - top - bottom
    values = [float(value) for _, value in items]
    min_value = min(values) if values else 0.0
    max_value = max(values) if values else 1.0
    value_span = max(max_value - min_value, 1.0)
    year_span = max(items[-1][0] - items[0][0], 1) if items else 1

    def xy(year: int, value: int | float) -> tuple[float, float]:
        x = left + ((year - items[0][0]) / year_span) * plot_width
        y = top + (1 - ((float(value) - min_value) / value_span)) * plot_height
        return x, y

    points = [xy(year, value) for year, value in items]
    path = " ".join(("M" if idx == 0 else "L") + f"{x:.2f},{y:.2f}" for idx, (x, y) in enumerate(points))

    parts = [svg_header(width, height), title_text(title, width)]
    for step in range(5):
        y = top + step * (plot_height / 4)
        parts.append(f'<line x1="{left}" y1="{y:.2f}" x2="{width - right}" y2="{y:.2f}" stroke="{GRID}"/>')
    parts.append(f'<path d="{path}" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    for year, value in items:
        x, y = xy(year, value)
        parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3.5" fill="{CYAN}"/>')
    for year in [items[0][0], items[len(items) // 2][0], items[-1][0]] if items else []:
        x, _ = xy(year, min_value)
        parts.append(f'<text x="{x:.2f}" y="{height - 24}" class="tick" text-anchor="middle">{year}</text>')
    parts.append(svg_footer())
    output_path.write_text("\n".join(parts), encoding="utf-8")


def svg_header(width: int, height: int) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
<style>
  .title {{ font: 700 24px Arial, sans-serif; fill: {INK}; }}
  .label {{ font: 600 13px Arial, sans-serif; fill: {INK}; }}
  .value {{ font: 600 13px Arial, sans-serif; fill: {MUTED}; }}
  .tick {{ font: 600 12px Arial, sans-serif; fill: {MUTED}; }}
</style>
<rect width="100%" height="100%" fill="#ffffff"/>"""


def title_text(title: str, width: int) -> str:
    return f'<text x="{width / 2:.0f}" y="38" class="title" text-anchor="middle">{escape(title)}</text>'


def svg_footer() -> str:
    return "</svg>"

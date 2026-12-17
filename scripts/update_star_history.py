#!/usr/bin/env python3
"""Fetch real GitHub stargazer timestamps and render self-updating light/dark Star History SVGs.

Why this exists:
  1. GitHub's 2026 stargazers API restriction prevents unauthenticated third-party services
     (such as api.star-history.com) from reading full stargazer timestamps for many repos.
  2. Both api.star-history.com and GitHub's camo proxy enforce aggressive 24h+ HTTP caching
     (s-maxage=86400), causing embedded external charts to stall on stale counts.
  3. Running inside the repo's own GitHub Actions workflow with `${{ github.token }}` grants
     authorized access to `/repos/{owner}/{repo}/stargazers` (with zero personal tokens or
     third-party dependencies) and commits fresh local SVGs on every new star + schedule.

Python 3.10+ standard library only.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape

DEFAULT_REPO = "Ferry1231/EasyARIS"
DEFAULT_OUTPUT_DIR = Path("assets/star-history")
MAX_FULL_FETCH_PAGES = 40  # Up to 4,000 stars fetched exhaustively (100/page)
REST_STARGAZER_PAGE_CAP = 400  # GitHub REST stargazers pagination limit (40,000 stars)
SAMPLE_PAGES = 30  # Evenly spaced pages sampled when > 4,000 stars


@dataclass(frozen=True)
class ThemePalette:
    name: str
    bg: str
    card_stroke: str
    plot_bg: str
    grid: str
    axis: str
    text_primary: str
    text_secondary: str
    text_muted: str
    line_stroke: str
    area_top: str
    area_top_opacity: str
    area_bottom_opacity: str
    dot_halo: str
    dot_core: str
    pill_bg: str
    pill_stroke: str
    pill_text: str
    badge_bg: str
    badge_stroke: str
    badge_star: str
    badge_text: str


LIGHT_THEME = ThemePalette(
    name="light",
    bg="#FAF8F4",
    card_stroke="#E5DED3",
    plot_bg="#FFFFFF",
    grid="#ECE6DC",
    axis="#9C9286",
    text_primary="#1E242B",
    text_secondary="#4B5563",
    text_muted="#7A736A",
    line_stroke="#B85D3B",
    area_top="#B85D3B",
    area_top_opacity="0.18",
    area_bottom_opacity="0.01",
    dot_halo="#B85D3B",
    dot_core="#B85D3B",
    pill_bg="#FFFFFF",
    pill_stroke="#E5DED3",
    pill_text="#1E242B",
    badge_bg="#F4ECE4",
    badge_stroke="#E5CFC1",
    badge_star="#C25E38",
    badge_text="#7C3419",
)

DARK_THEME = ThemePalette(
    name="dark",
    bg="#0D1117",
    card_stroke="#26303D",
    plot_bg="#131922",
    grid="#222B36",
    axis="#6E7B8B",
    text_primary="#F0F3F7",
    text_secondary="#C2CBD6",
    text_muted="#8B96A5",
    line_stroke="#E27D57",
    area_top="#E27D57",
    area_top_opacity="0.24",
    area_bottom_opacity="0.02",
    dot_halo="#E27D57",
    dot_core="#F4A27E",
    pill_bg="#18202B",
    pill_stroke="#2E3A4B",
    pill_text="#F0F3F7",
    badge_bg="#261A16",
    badge_stroke="#5C3223",
    badge_star="#F0946E",
    badge_text="#F6C3AD",
)


def parse_iso_utc(ts: str) -> datetime:
    cleaned = ts.strip()
    if cleaned.endswith("Z"):
        cleaned = cleaned[:-1] + "+00:00"
    dt = datetime.fromisoformat(cleaned)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def format_iso_utc(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _github_get_urllib(url: str, accept: str, token: str | None) -> tuple[Any, dict[str, str]]:
    headers = {
        "Accept": accept,
        "User-Agent": "EasyARIS-StarHistory/1.0",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        raw = resp.read().decode("utf-8")
        resp_headers = {k.lower(): v for k, v in resp.headers.items()}
        return json.loads(raw), resp_headers


def _github_get_gh_cli(endpoint: str, accept: str) -> Any:
    cmd = ["gh", "api", "-H", f"Accept: {accept}", endpoint]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError(f"gh api failed ({proc.returncode}): {proc.stderr.strip()}")
    return json.loads(proc.stdout)


def github_api_get(endpoint: str, *, accept: str, token: str | None, use_gh_fallback: bool = True) -> Any:
    """Query GitHub REST API via urllib (with token) or gh CLI fallback locally."""
    url = f"https://api.github.com/{endpoint.lstrip('/')}"
    if token:
        data, _ = _github_get_urllib(url, accept=accept, token=token)
        return data
    if use_gh_fallback and shutil.which("gh"):
        return _github_get_gh_cli(endpoint.lstrip("/"), accept=accept)
    data, _ = _github_get_urllib(url, accept=accept, token=None)
    return data


def _sample_page_numbers(total_pages: int) -> list[int]:
    capped = min(total_pages, REST_STARGAZER_PAGE_CAP)
    if capped <= MAX_FULL_FETCH_PAGES:
        return list(range(1, capped + 1))
    pages = {1, capped}
    for i in range(1, SAMPLE_PAGES - 1):
        p = 1 + round(i * (capped - 1) / (SAMPLE_PAGES - 1))
        pages.add(max(1, min(capped, p)))
    return sorted(pages)


def fetch_star_history(
    repo: str,
    *,
    token: str | None = None,
    existing_history: dict[str, Any] | None = None,
    now_utc: datetime | None = None,
    use_gh_fallback: bool = True,
) -> dict[str, Any]:
    """Fetch canonical repo metadata and real stargazer timeline from GitHub API."""
    now = (now_utc or datetime.now(timezone.utc)).astimezone(timezone.utc)
    meta = github_api_get(
        f"repos/{repo}",
        accept="application/vnd.github+json",
        token=token,
        use_gh_fallback=use_gh_fallback,
    )
    canonical_repo = str(meta.get("full_name") or repo)
    created_at = str(meta.get("created_at") or format_iso_utc(now))
    stargazers_count = int(meta.get("stargazers_count") or 0)

    points: list[dict[str, Any]] = [{"t": created_at, "stars": 0}]
    fetch_mode = "exact"

    if stargazers_count > 0:
        total_pages = max(1, math.ceil(stargazers_count / 100))
        pages_to_fetch = _sample_page_numbers(total_pages)
        is_sampled = len(pages_to_fetch) < total_pages or total_pages > REST_STARGAZER_PAGE_CAP
        if is_sampled:
            fetch_mode = "sampled"

        fetched_points: list[tuple[datetime, int]] = []
        try:
            for page in pages_to_fetch:
                items = github_api_get(
                    f"repos/{canonical_repo}/stargazers?per_page=100&page={page}",
                    accept="application/vnd.github.star+json",
                    token=token,
                    use_gh_fallback=use_gh_fallback,
                )
                if not isinstance(items, list) or not items:
                    break
                if not is_sampled:
                    base_idx = (page - 1) * 100
                    for offset, item in enumerate(items, start=1):
                        ts = item.get("starred_at")
                        if ts:
                            fetched_points.append((parse_iso_utc(ts), base_idx + offset))
                else:
                    # Keep first & last timestamp of each sampled page for accurate curve shape
                    first_ts = items[0].get("starred_at")
                    last_ts = items[-1].get("starred_at")
                    base_idx = (page - 1) * 100
                    if first_ts:
                        fetched_points.append((parse_iso_utc(first_ts), base_idx + 1))
                    if last_ts and len(items) > 1:
                        fetched_points.append((parse_iso_utc(last_ts), base_idx + len(items)))
        except (urllib.error.HTTPError, urllib.error.URLError, RuntimeError) as exc:
            fetch_mode = "aggregate_fallback"
            print(
                f"Warning: stargazers endpoint unavailable ({exc}); preserving prior points + aggregate count.",
                file=sys.stderr,
            )
            if existing_history and isinstance(existing_history.get("points"), list):
                for pt in existing_history["points"]:
                    if isinstance(pt, dict) and "t" in pt and "stars" in pt and int(pt["stars"]) > 0:
                        fetched_points.append((parse_iso_utc(str(pt["t"])), int(pt["stars"])))

        # Preserve historical post-cap snapshots if repo exceeds REST 40k cap
        if existing_history and isinstance(existing_history.get("points"), list) and stargazers_count > 40000:
            max_fetched_t = max((t for t, _ in fetched_points), default=parse_iso_utc(created_at))
            for pt in existing_history["points"]:
                if isinstance(pt, dict) and "t" in pt and "stars" in pt:
                    pt_t = parse_iso_utc(str(pt["t"]))
                    if pt_t > max_fetched_t:
                        fetched_points.append((pt_t, int(pt["stars"])))

        fetched_points.sort(key=lambda pair: (pair[0], pair[1]))

        # Deduplicate identical timestamps (keep highest count at that second)
        deduped: list[tuple[datetime, int]] = []
        created_dt = parse_iso_utc(created_at)
        for dt, count in fetched_points:
            if dt < created_dt:
                dt = created_dt
            if deduped and deduped[-1][0] == dt:
                deduped[-1] = (dt, max(deduped[-1][1], count))
            else:
                deduped.append((dt, count))

        # Reconcile final count with authoritative stargazers_count
        if deduped:
            # Cap any stale intermediate counts if unstars occurred on aggregate fallback
            if fetch_mode == "exact" and deduped[-1][1] != stargazers_count:
                deduped[-1] = (deduped[-1][0], stargazers_count)
            elif fetch_mode != "exact" and deduped[-1][1] != stargazers_count:
                deduped.append((now, stargazers_count))
        else:
            deduped.append((now, stargazers_count))

        for dt, count in deduped:
            points.append({"t": format_iso_utc(dt), "stars": int(count)})

    return {
        "schema_version": "1.0",
        "repo": canonical_repo,
        "created_at": created_at,
        "updated_date": now.strftime("%Y-%m-%d"),
        "updated_at": format_iso_utc(now),
        "stargazers_count": stargazers_count,
        "fetch_mode": fetch_mode,
        "points": points,
    }


def _nice_y_axis(max_val: int) -> tuple[int, list[int]]:
    """Choose clean human-friendly Y-axis upper bound and 4-6 tick intervals."""
    if max_val <= 4:
        return 5, [0, 1, 2, 3, 4, 5]
    if max_val <= 10:
        return 10, [0, 2, 4, 6, 8, 10]

    # Pad ~12% above max so endpoint badge has generous breathing room
    padded = max_val * 1.12
    raw_step = padded / 5.5
    mag = 10 ** math.floor(math.log10(raw_step))
    norm = raw_step / mag
    if norm <= 1.2:
        step = int(1 * mag)
    elif norm <= 2.2:
        step = int(2 * mag)
    elif norm <= 3.0 and mag >= 10:
        step = int(2.5 * mag)
    elif norm <= 5.5:
        step = int(5 * mag)
    else:
        step = int(10 * mag)

    top = int(math.ceil(padded / step) * step)
    ticks = list(range(0, top + 1, step))
    if ticks[-1] < max_val:
        top += step
        ticks.append(top)
    return ticks[-1], ticks


def _format_count(n: int) -> str:
    if n >= 1_000_000:
        val = n / 1_000_000
        return f"{val:.1f}M".rstrip("0").rstrip(".")
    if n >= 10_000:
        val = n / 1_000
        return f"{val:.1f}k".rstrip("0").rstrip(".")
    if n >= 1_000:
        val = n / 1_000
        return f"{val:.1f}k".rstrip("0").rstrip(".") if n % 1000 != 0 else f"{n // 1000}k"
    return str(n)


def _format_comma(n: int) -> str:
    return f"{n:,}"


def _build_x_ticks(start_dt: datetime, end_dt: datetime, tick_count: int = 6) -> list[tuple[datetime, str]]:
    """Compute clean UTC time ticks snapped to round boundaries when possible."""
    span_seconds = max(3600.0, (end_dt - start_dt).total_seconds())
    span_days = span_seconds / 86400.0
    ticks: list[tuple[datetime, str]] = []

    if span_days <= 3.5:
        # Pick a clean hour step (1, 2, 3, 4, 6, 12) so ~5-6 ticks land on :00 UTC
        span_hours = span_seconds / 3600.0
        hour_step = 1
        for cand in (1, 2, 3, 4, 6, 12):
            if span_hours / cand <= 6.2:
                hour_step = cand
                break
        first_hour = start_dt.replace(minute=0, second=0, microsecond=0)
        if first_hour < start_dt:
            first_hour += timedelta(hours=1)
        rem = first_hour.hour % hour_step
        if rem != 0:
            first_hour += timedelta(hours=(hour_step - rem))
        cur = first_hour
        while cur <= end_dt:
            ticks.append((cur, cur.strftime("%b %d %H:00")))
            cur += timedelta(hours=hour_step)
        if len(ticks) < 2:
            for i in range(tick_count):
                dt = start_dt + timedelta(seconds=span_seconds * i / (tick_count - 1))
                ticks.append((dt, dt.strftime("%b %d %H:%M")))
        return ticks

    if span_days <= 60:
        for i in range(tick_count):
            frac = i / (tick_count - 1)
            dt = start_dt + timedelta(seconds=span_seconds * frac)
            ticks.append((dt, dt.strftime("%b %d")))
    elif span_days <= 420:
        for i in range(tick_count):
            frac = i / (tick_count - 1)
            dt = start_dt + timedelta(seconds=span_seconds * frac)
            ticks.append((dt, dt.strftime("%b %Y")))
    else:
        for i in range(tick_count):
            frac = i / (tick_count - 1)
            dt = start_dt + timedelta(seconds=span_seconds * frac)
            ticks.append((dt, dt.strftime("%Y-%m")))
    return ticks


def _downsample_points(coords: list[tuple[float, float]], max_points: int = 240) -> list[tuple[float, float]]:
    """Keep SVG file size compact while preserving exact shape & final point."""
    if len(coords) <= max_points:
        return coords
    out = [coords[0]]
    interior = coords[1:-1]
    stride = len(interior) / (max_points - 2)
    for i in range(max_points - 2):
        idx = min(len(interior) - 1, int(round(i * stride)))
        out.append(interior[idx])
    out.append(coords[-1])
    return out


def render_star_history_svg(history: dict[str, Any], theme: ThemePalette) -> str:
    """Render a crisp, GitHub-safe, pure-vector Star History SVG for the given theme."""
    repo = str(history.get("repo") or DEFAULT_REPO)
    total_stars = int(history.get("stargazers_count") or 0)
    updated_date = str(history.get("updated_date") or datetime.now(timezone.utc).strftime("%Y-%m-%d"))

    raw_points = history.get("points") or []
    parsed: list[tuple[datetime, int]] = []
    for pt in raw_points:
        if isinstance(pt, dict) and "t" in pt and "stars" in pt:
            parsed.append((parse_iso_utc(str(pt["t"])), int(pt["stars"])))
    if not parsed:
        now = datetime.now(timezone.utc)
        parsed = [(now - timedelta(days=1), 0), (now, total_stars)]

    parsed.sort(key=lambda pair: (pair[0], pair[1]))

    # Like star-history.com, anchor X-axis at first star (with a brief baseline tick)
    # so repos initialized privately days/months before launch don't waste the left side.
    positive_pts = [(dt, c) for dt, c in parsed if c > 0]
    if len(positive_pts) >= 2:
        first_star_dt = positive_pts[0][0]
        last_star_dt = positive_pts[-1][0]
        lead_seconds = max(300.0, min(1800.0, (last_star_dt - first_star_dt).total_seconds() * 0.02))
        baseline_dt = first_star_dt - timedelta(seconds=lead_seconds)
        plot_series: list[tuple[datetime, int]] = [(baseline_dt, 0)] + positive_pts
    else:
        plot_series = list(parsed)

    start_dt = plot_series[0][0]
    end_dt = plot_series[-1][0]

    # Extend timeline cleanly to updated_at when the repo stays live past the last star
    updated_dt = parse_iso_utc(str(history.get("updated_at") or f"{updated_date}T00:00:00Z"))
    if updated_dt > end_dt:
        plot_series.append((updated_dt, plot_series[-1][1]))
        end_dt = updated_dt

    if (end_dt - start_dt).total_seconds() < 3600:
        start_dt = end_dt - timedelta(hours=1)
        if len(plot_series) == 1:
            plot_series.insert(0, (start_dt, 0))

    # Canvas & plot geometry
    width = 840
    height = 490
    plot_left = 84.0
    plot_right = 794.0
    plot_top = 86.0
    plot_bottom = 412.0
    plot_w = plot_right - plot_left
    plot_h = plot_bottom - plot_top

    max_star_val = max([total_stars] + [c for _, c in plot_series])
    y_max, y_ticks = _nice_y_axis(max_star_val)

    total_span = max(1.0, (end_dt - start_dt).total_seconds())

    def to_x(dt: datetime) -> float:
        frac = (dt - start_dt).total_seconds() / total_span
        return plot_left + max(0.0, min(1.0, frac)) * plot_w

    def to_y(val: int) -> float:
        frac = val / float(max(1, y_max))
        return plot_bottom - max(0.0, min(1.0, frac)) * plot_h

    coords = [(to_x(dt), to_y(stars)) for dt, stars in plot_series]
    coords = _downsample_points(coords, max_points=260)

    line_d = "M " + " L ".join(f"{x:.2f} {y:.2f}" for x, y in coords)
    area_d = (
        f"M {coords[0][0]:.2f} {plot_bottom:.2f} "
        + " ".join(f"L {x:.2f} {y:.2f}" for x, y in coords)
        + f" L {coords[-1][0]:.2f} {plot_bottom:.2f} Z"
    )
    end_x, end_y = coords[-1]

    # X-axis ticks
    x_ticks = _build_x_ticks(start_dt, end_dt, tick_count=6)

    # Dynamic header badge width (balanced left/right padding)
    badge_label = f"{_format_comma(total_stars)} {'star' if total_stars == 1 else 'stars'}"
    badge_w = max(92.0, 42.0 + len(badge_label) * 7.2)
    badge_x = plot_right - badge_w

    # Dynamic legend box width
    legend_w = max(144.0, 42.0 + len(repo) * 7.3)
    legend_x = plot_left + 16
    legend_y = plot_top + 14

    # Live callout label near endpoint (offset slightly left so it never clips)
    callout_text = _format_comma(total_stars)
    callout_w = max(36.0, 16.0 + len(callout_text) * 7.8)
    callout_x = min(plot_right - callout_w - 6, max(plot_left + 6, end_x - callout_w - 10))
    callout_y = max(plot_top + 10, end_y - 28)

    font_sans = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
    font_mono = "ui-monospace, SFMono-Regular, SF Mono, Menlo, Consolas, monospace"
    grad_id = f"areaGrad_{theme.name}"

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{xml_escape(repo)} Star History ({total_stars} stars)">',
        "  <defs>",
        f'    <linearGradient id="{grad_id}" x1="0" y1="0" x2="0" y2="1">',
        f'      <stop offset="0%" stop-color="{theme.area_top}" stop-opacity="{theme.area_top_opacity}"/>',
        f'      <stop offset="100%" stop-color="{theme.area_top}" stop-opacity="{theme.area_bottom_opacity}"/>',
        "    </linearGradient>",
        f'    <clipPath id="plotClip_{theme.name}">',
        f'      <rect x="{plot_left:.1f}" y="{plot_top:.1f}" width="{plot_w:.1f}" height="{plot_h:.1f}"/>',
        "    </clipPath>",
        "  </defs>",
        "",
        "  <!-- Card frame -->",
        f'  <rect x="0.75" y="0.75" width="{width - 1.5:.2f}" height="{height - 1.5:.2f}" rx="14" fill="{theme.bg}" stroke="{theme.card_stroke}" stroke-width="1.5"/>',
        "",
        "  <!-- Header -->",
        '  <g transform="translate(30, 26)">',
        f'    <path d="M11 1.5l2.75 5.57 6.15.89-4.45 4.34 1.05 6.12L11 15.53 5.5 18.42l1.05-6.12L2.1 7.96l6.15-.89L11 1.5z" fill="{theme.badge_star}"/>',
        f'    <text x="29" y="16" font-family="{font_sans}" font-size="18" font-weight="700" fill="{theme.text_primary}">Star History</text>',
        f'    <text x="148" y="16" font-family="{font_mono}" font-size="13" font-weight="500" fill="{theme.text_muted}">{xml_escape(repo)}</text>',
        "  </g>",
        "",
        "  <!-- Live star counter badge -->",
        f'  <g transform="translate({badge_x:.1f}, 22)">',
        f'    <rect x="0" y="0" width="{badge_w:.1f}" height="30" rx="15" fill="{theme.badge_bg}" stroke="{theme.badge_stroke}" stroke-width="1.2"/>',
        f'    <path d="M17 8.2l1.85 3.75 4.14.6-3 2.92.71 4.12L17 17.64l-3.7 1.95.71-4.12-3-2.92 4.14-.6L17 8.2z" fill="{theme.badge_star}"/>',
        f'    <text x="30" y="19.5" font-family="{font_sans}" font-size="13" font-weight="700" fill="{theme.badge_text}">{xml_escape(badge_label)}</text>',
        "  </g>",
        "",
        "  <!-- Plot canvas -->",
        f'  <rect x="{plot_left:.1f}" y="{plot_top:.1f}" width="{plot_w:.1f}" height="{plot_h:.1f}" rx="8" fill="{theme.plot_bg}" stroke="{theme.grid}" stroke-width="1"/>',
        "",
        "  <!-- Horizontal gridlines & Y ticks -->",
    ]

    for yv in y_ticks:
        yp = to_y(yv)
        if yv > 0:
            lines.append(
                f'  <line x1="{plot_left:.1f}" y1="{yp:.2f}" x2="{plot_right:.1f}" y2="{yp:.2f}" stroke="{theme.grid}" stroke-width="1" stroke-dasharray="4 4"/>'
            )
        lines.append(
            f'  <text x="{plot_left - 12:.1f}" y="{yp + 4:.2f}" text-anchor="end" font-family="{font_mono}" font-size="11.5" fill="{theme.text_muted}">{xml_escape(_format_count(yv))}</text>'
        )

    lines.extend(["", "  <!-- X ticks -->"])
    for idx, (dt, label) in enumerate(x_ticks):
        xp = to_x(dt)
        lines.append(
            f'  <line x1="{xp:.2f}" y1="{plot_top:.1f}" x2="{xp:.2f}" y2="{plot_bottom:.1f}" stroke="{theme.grid}" stroke-width="1" stroke-opacity="0.55"/>'
        )
        lines.append(
            f'  <line x1="{xp:.2f}" y1="{plot_bottom:.1f}" x2="{xp:.2f}" y2="{plot_bottom + 5:.1f}" stroke="{theme.axis}" stroke-width="1.2"/>'
        )
        if xp - plot_left < 45:
            anchor = "start"
        elif plot_right - xp < 45:
            anchor = "end"
        else:
            anchor = "middle"
        lines.append(
            f'  <text x="{xp:.2f}" y="{plot_bottom + 22:.1f}" text-anchor="{anchor}" font-family="{font_mono}" font-size="11" fill="{theme.text_muted}">{xml_escape(label)}</text>'
        )

    lines.extend(
        [
            "",
            "  <!-- Axes -->",
            f'  <line x1="{plot_left:.1f}" y1="{plot_top:.1f}" x2="{plot_left:.1f}" y2="{plot_bottom:.1f}" stroke="{theme.axis}" stroke-width="1.5"/>',
            f'  <line x1="{plot_left:.1f}" y1="{plot_bottom:.1f}" x2="{plot_right:.1f}" y2="{plot_bottom:.1f}" stroke="{theme.axis}" stroke-width="1.5"/>',
            "",
            "  <!-- Area fill and star curve -->",
            f'  <g clip-path="url(#plotClip_{theme.name})">',
            f'    <path d="{area_d}" fill="url(#{grad_id})"/>',
            f'    <path d="{line_d}" fill="none" stroke="{theme.line_stroke}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>',
            "  </g>",
            "",
            "  <!-- Live endpoint marker & callout -->",
            f'  <circle cx="{end_x:.2f}" cy="{end_y:.2f}" r="8" fill="{theme.dot_halo}" fill-opacity="0.22"/>',
            f'  <circle cx="{end_x:.2f}" cy="{end_y:.2f}" r="4.2" fill="{theme.dot_core}" stroke="{theme.plot_bg}" stroke-width="1.8"/>',
            f'  <rect x="{callout_x:.1f}" y="{callout_y:.1f}" width="{callout_w:.1f}" height="22" rx="6" fill="{theme.pill_bg}" stroke="{theme.pill_stroke}" stroke-width="1"/>',
            f'  <text x="{callout_x + callout_w / 2:.1f}" y="{callout_y + 15:.1f}" text-anchor="middle" font-family="{font_mono}" font-size="11.5" font-weight="700" fill="{theme.line_stroke}">{xml_escape(callout_text)}</text>',
            "",
            "  <!-- Legend box -->",
            f'  <g transform="translate({legend_x:.1f}, {legend_y:.1f})">',
            f'    <rect x="0" y="0" width="{legend_w:.1f}" height="32" rx="8" fill="{theme.pill_bg}" stroke="{theme.pill_stroke}" stroke-width="1.2"/>',
            f'    <circle cx="16" cy="16" r="4.5" fill="{theme.line_stroke}"/>',
            f'    <text x="28" y="20" font-family="{font_mono}" font-size="12" font-weight="600" fill="{theme.pill_text}">{xml_escape(repo)}</text>',
            "  </g>",
            "",
            "  <!-- Axis labels & footer -->",
            f'  <text x="26" y="{(plot_top + plot_bottom) / 2:.1f}" text-anchor="middle" font-family="{font_sans}" font-size="12.5" font-weight="600" fill="{theme.text_secondary}" transform="rotate(-90 26 {(plot_top + plot_bottom) / 2:.1f})">GitHub Stars</text>',
            f'  <text x="{(plot_left + plot_right) / 2:.1f}" y="460" text-anchor="middle" font-family="{font_sans}" font-size="12.5" font-weight="600" fill="{theme.text_secondary}">Date (UTC)</text>',
            f'  <text x="{plot_right:.1f}" y="472" text-anchor="end" font-family="{font_mono}" font-size="10.5" fill="{theme.text_muted}">Auto-updated via GitHub Actions · {xml_escape(updated_date)} UTC</text>',
            "</svg>",
            "",
        ]
    )
    return "\n".join(lines)


def _materially_unchanged(prev: dict[str, Any] | None, curr: dict[str, Any]) -> bool:
    """Avoid noisy commits when star count, timestamps, and calendar day have not changed."""
    if not prev:
        return False
    return (
        prev.get("repo") == curr.get("repo")
        and prev.get("stargazers_count") == curr.get("stargazers_count")
        and prev.get("updated_date") == curr.get("updated_date")
        and prev.get("points") == curr.get("points")
    )


def write_star_history_assets(
    history: dict[str, Any],
    output_dir: Path,
    *,
    force: bool = False,
) -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    history_path = output_dir / "history.json"
    light_path = output_dir / "star-history-light.svg"
    dark_path = output_dir / "star-history-dark.svg"

    prev: dict[str, Any] | None = None
    if history_path.is_file():
        try:
            prev = json.loads(history_path.read_text(encoding="utf-8"))
        except Exception:
            prev = None

    if not force and light_path.is_file() and dark_path.is_file() and _materially_unchanged(prev, history):
        return {
            "ok": True,
            "changed": False,
            "repo": history["repo"],
            "stargazers_count": history["stargazers_count"],
            "light_svg": str(light_path),
            "dark_svg": str(dark_path),
            "history_json": str(history_path),
        }

    # Keep history.json deterministic when only updated_at seconds differ on same day
    normalized_history = dict(history)
    light_svg = render_star_history_svg(normalized_history, LIGHT_THEME)
    dark_svg = render_star_history_svg(normalized_history, DARK_THEME)

    history_path.write_text(json.dumps(normalized_history, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    light_path.write_text(light_svg, encoding="utf-8")
    dark_path.write_text(dark_svg, encoding="utf-8")

    return {
        "ok": True,
        "changed": True,
        "repo": normalized_history["repo"],
        "stargazers_count": normalized_history["stargazers_count"],
        "points_count": len(normalized_history.get("points", [])),
        "light_svg": str(light_path),
        "dark_svg": str(dark_path),
        "history_json": str(history_path),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Fetch live GitHub stargazer timestamps and render light/dark Star History SVGs."
    )
    parser.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY") or DEFAULT_REPO)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    parser.add_argument("--from-json", type=Path, default=None, help="Render SVGs from an existing history.json file (offline)")
    parser.add_argument("--force", action="store_true", help="Rewrite SVGs even if star history is unchanged")
    args = parser.parse_args(argv)

    existing_path = args.output_dir / "history.json"
    existing_history: dict[str, Any] | None = None
    if existing_path.is_file():
        try:
            existing_history = json.loads(existing_path.read_text(encoding="utf-8"))
        except Exception:
            existing_history = None

    if args.from_json:
        history = json.loads(args.from_json.read_text(encoding="utf-8"))
    else:
        token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or None
        history = fetch_star_history(
            args.repo,
            token=token,
            existing_history=existing_history,
        )

    result = write_star_history_assets(history, args.output_dir, force=args.force)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

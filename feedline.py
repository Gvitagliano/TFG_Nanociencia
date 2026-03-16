from __future__ import annotations

from dataclasses import dataclass

import gdstk


@dataclass(frozen=True)
class CPWFeedlineSpec:
    length: float
    trace_width: float
    gap: float
    layer: int = 1
    datatype: int = 0


def build_straight_cpw_feedline(spec: CPWFeedlineSpec) -> tuple[gdstk.Polygon, tuple[gdstk.Polygon, ...]]:
    if spec.length <= 0:
        raise ValueError("length must be positive.")
    if spec.trace_width <= 0:
        raise ValueError("trace_width must be positive.")
    if spec.gap <= 0:
        raise ValueError("gap must be positive.")

    points = [(0.0, 0.0), (spec.length, 0.0)]
    conductor_path = gdstk.FlexPath(
        points,
        spec.trace_width,
        layer=spec.layer,
        datatype=spec.datatype,
        ends="flush",
    )
    outer_path = gdstk.FlexPath(
        points,
        spec.trace_width + 2.0 * spec.gap,
        layer=spec.layer,
        datatype=spec.datatype,
        ends="flush",
    )

    conductor = conductor_path.to_polygons()[0]
    outer = outer_path.to_polygons()[0]
    gaps = tuple(gdstk.boolean(outer, conductor, "not", layer=spec.layer, datatype=spec.datatype))
    return conductor, gaps

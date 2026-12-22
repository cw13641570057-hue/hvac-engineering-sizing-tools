"""Lightweight HVAC smoke-exhaust airflow and duct sizing calculations."""
import math

STANDARD_RECT_MM = [160, 200, 250, 320, 400, 500, 630, 800, 1000, 1250, 1600, 2000]


def calc_smoke_exhaust_airflow(area_m2: float, height_m: float, mode: str = "garage_6ach", margin: float = 1.10) -> dict:
    """Calculate design smoke extraction airflow (m3/h & CFM) and recommended trunk duct size."""
    if area_m2 <= 0 or height_m <= 0:
        raise ValueError("Area and height must be positive.")
    if mode == "garage_6ach":
        base_cmh = area_m2 * height_m * 6.0
    elif mode == "commercial_60":
        base_cmh = area_m2 * 60.0
    elif mode == "warehouse_90":
        base_cmh = area_m2 * 90.0
    else:
        raise ValueError(f"Unsupported mode: {mode}")

    design_cmh = round(base_cmh * margin / 100.0) * 100
    design_cfm = round(design_cmh * 0.588578)
    # Smoke trunk velocity ~13 m/s
    req_area = design_cmh / 3600.0 / 13.0
    w_mm, h_mm = pick_rectangular_duct(req_area, max_ratio=2.5)
    return {
        "design_cmh": design_cmh,
        "design_cfm": design_cfm,
        "trunk_duct_mm": (w_mm, h_mm),
    }


def pick_rectangular_duct(required_area_m2: float, max_ratio: float = 2.0) -> tuple[int, int]:
    """Select the smallest standard rectangular duct (mm x mm) meeting required cross-section area."""
    best = (2000, 1250)
    best_diff = float("inf")
    for i, w in enumerate(STANDARD_RECT_MM):
        for h in STANDARD_RECT_MM[: i + 1]:
            if w / h > max_ratio:
                continue
            area = (w / 1000.0) * (h / 1000.0)
            if area >= required_area_m2 and (area - required_area_m2) < best_diff:
                best_diff = area - required_area_m2
                best = (w, h)
    return best


def calc_duct_sizing(airflow_cmh: float, target_velocity_ms: float = 7.0, max_ratio: float = 2.0, length_m: float = 50.0) -> dict:
    """Calculate rectangular duct dimensions, Huebscher equivalent diameter, and composite board area (+8% waste)."""
    if airflow_cmh <= 0 or target_velocity_ms <= 0 or length_m <= 0:
        raise ValueError("Airflow, velocity, and length must be positive.")
    req_area = airflow_cmh / 3600.0 / target_velocity_ms
    w_mm, h_mm = pick_rectangular_duct(req_area, max_ratio=max_ratio)
    act_area = (w_mm / 1000.0) * (h_mm / 1000.0)
    act_vel = round(airflow_cmh / 3600.0 / act_area, 2)
    # Huebscher equivalent circular diameter (mm)
    eq_dia_mm = round(1.30 * (((w_mm * h_mm) ** 0.625) / ((w_mm + h_mm) ** 0.25)))
    perimeter_m = 2.0 * (w_mm + h_mm) / 1000.0
    board_area_m2 = round(perimeter_m * length_m * 1.08, 1)
    return {
        "rect_mm": (w_mm, h_mm),
        "actual_velocity_ms": act_vel,
        "huebscher_eq_dia_mm": eq_dia_mm,
        "composite_board_m2": board_area_m2,
    }

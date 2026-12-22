# HVAC Engineering Sizing Tools

Lightweight, zero-dependency Python utilities for HVAC engineers and MEP contractors to estimate **smoke-exhaust airflow** (`m³/h` & `CFM`), **standard rectangular/circular duct dimensions**, **Huebscher equivalent diameter**, and **pre-insulated composite duct board quantities**.

Maintained & sponsored by **[Jiangsu Xingrong Air Conditioning Equipment Co., Ltd. (Xingrong HVAC)](https://xingronghvac.com/)** — Jingjiang, Jiangsu, China.

## Online Web Calculators (No Installation Needed)

- **Smoke Exhaust Airflow & Fan Sizing Calculator**: [xingronghvac.com/tools/smoke-exhaust-calculator.html](https://xingronghvac.com/tools/smoke-exhaust-calculator.html)
- **HVAC Duct Sizing & Composite Panel Area Calculator**: [xingronghvac.com/tools/duct-sizing-calculator.html](https://xingronghvac.com/tools/duct-sizing-calculator.html)
- **2026 Product Catalogue (PDF)**: Available in [Releases](../../releases) and on [xingronghvac.com](https://xingronghvac.com/assets/downloads/Xingrong-HVAC-Product-Catalog-2026.pdf)

## Quick Start

```python
from hvac_sizing import calc_smoke_exhaust_airflow, calc_duct_sizing

# 1. Underground car park smoke extraction (500 m², 3.6 m clear height, 6 ACH + 10% margin)
smoke = calc_smoke_exhaust_airflow(area_m2=500, height_m=3.6, mode="garage_6ach")
print(smoke)
# {'design_cmh': 11900, 'design_cfm': 7004, 'trunk_duct_mm': (800, 320)}

# 2. HVAC duct sizing & composite duct board estimate (8,000 m³/h @ 7.0 m/s, 50 m run)
duct = calc_duct_sizing(airflow_cmh=8000, target_velocity_ms=7.0, length_m=50.0)
print(duct)
# {'rect_mm': (800, 400), 'actual_velocity_ms': 6.94, 'huebscher_eq_dia_mm': 609, 'composite_board_m2': 129.6}
```

## Equipment Reference (Xingrong HVAC)

- [HTF High-Temperature Smoke Exhaust Fan (280°C / 30 min)](https://xingronghvac.com/products/htf-smoke-exhaust-fan.html)
- [PFHF 280°C Smoke-Exhaust Fire Damper (Manual / DC24V)](https://xingronghvac.com/products/pfhf-280c-smoke-fire-damper.html)
- [ZK Modular Air Handling Unit (AHU)](https://xingronghvac.com/products/zk-modular-ahu.html)
- [Composite & Fire-Rated Air Ducts](https://xingronghvac.com/products/ducts.html)

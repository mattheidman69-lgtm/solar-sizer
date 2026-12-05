"""Simple off-grid solar sizing calculator."""

def size_system(daily_wh, sun_hours=3.0, days_autonomy=2, panel_w=400,
                battery_v=48, depth_of_discharge=0.8, losses=0.8):
    array_w = daily_wh / (sun_hours * losses)
    panels = -(-array_w // panel_w)  # round up
    battery_wh = daily_wh * days_autonomy / depth_of_discharge
    return {
        "array_watts": round(array_w),
        "panels": int(panels),
        "battery_kwh": round(battery_wh / 1000, 1),
        "battery_ah": round(battery_wh / battery_v),
    }

if __name__ == "__main__":
    wh = float(input("Daily energy use (Wh): "))
    for k, v in size_system(wh).items():
        print(f"{k}: {v}")

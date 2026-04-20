import re

def parse_depth_range(depth_str):
    if not depth_str:
        return None, None

    depth_str = depth_str.lower().replace("m", "").strip()
    depth_str = depth_str.replace("–", "-").replace("—", "-")

    numbers = re.findall(r"\d+(?:\.\d+)?", depth_str)

    if not numbers:
        return None, None

    if len(numbers) == 1:
        val = float(numbers[0])
        return val, val

    depth_min, depth_max = map(float, numbers[:2])

    if depth_min > depth_max:
        depth_min, depth_max = depth_max, depth_min

    return depth_min, depth_max


def split_plus_values(value, max_items=3):
    if not value:
        return []

    parts = [p.strip() for p in value.split("+") if p.strip()]
    return parts[:max_items]


def parse_gps_points(gps_str, max_points=3):
    if not gps_str:
        return []

    coords = []
    parts = gps_str.split("+")

    for part in parts:
        try:
            lat_str, lon_str = part.split(",")
            lat = float(lat_str.strip())
            lon = float(lon_str.strip())

            if -90 <= lat <= 90 and -180 <= lon <= 180:
                coords.append((lat, lon))
        except ValueError:
            continue

    return coords[:max_points]
"""Read-only GLB 2.0 inventory. No external dependencies. Not a full validator."""
import argparse
import json
import struct
from pathlib import Path


def inspect(path):
    with path.open("rb") as stream:
        magic, version, size, length, kind = struct.unpack("<4sIII4s", stream.read(20))
        if (magic, version, kind) != (b"glTF", 2, b"JSON") or size != path.stat().st_size:
            raise ValueError("Invalid GLB header or file size")
        if length > size - 20 or length % 4 or length > 128 * 1024**2:
            raise ValueError("Invalid or oversized JSON chunk")
        model = json.loads(stream.read(length))
    prim = [p for m in model.get("meshes", []) for p in m["primitives"]]
    faces = 0
    for p in prim:
        mode = p.get("mode", 4)
        if mode not in (4, 5, 6):
            continue
        idx = p["indices"] if "indices" in p else p["attributes"]["POSITION"]
        if not isinstance(idx, int) or idx < 0:
            raise ValueError("Invalid accessor index")
        n = model["accessors"][idx]["count"]
        if mode == 4 and n % 3:
            raise ValueError("Incomplete triangle")
        faces += n // 3 if mode == 4 else max(0, n-2)
    return dict(file=path.name, bytes=size, meshes=len(model.get("meshes", [])),
                primitives=len(prim), triangles=faces,
                materials=len(model.get("materials", [])),
                materials_used=len({p["material"] for p in prim if "material" in p}),
                textures=len(model.get("textures", [])), images=len(model.get("images", [])),
                joints_per_skin=[len(s["joints"]) for s in model.get("skins", [])],
                clips=[a.get("name", "") for a in model.get("animations", [])])

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    failed = False
    for path in args.files:
        try:
            report = inspect(path)
            print(json.dumps(report, ensure_ascii=True))
        except (ValueError, KeyError, IndexError, TypeError, OSError, struct.error, AttributeError) as exc:
            print(json.dumps({"file": path.name, "error": str(exc)}))
            failed = True
    return int(failed)

if __name__ == "__main__":
    raise SystemExit(main())

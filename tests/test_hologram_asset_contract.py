"""Both repository and flattened Space images must serve their asset closure."""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ("szl-holo-v2.css", "szl-responsive-v3.css", "szl-holo-v2.js")


def stage_docker_payload(context, destination):
    copied = set()
    for line in (context / "Dockerfile").read_text(encoding="utf-8").splitlines():
        match = re.fullmatch(r"COPY (.+) (\./\S*)", line)
        if match is None:
            continue
        names, target = match.groups()
        sources = names.split()
        for source in sources:
            path = context / source
            if not path.exists():
                raise AssertionError(f"missing Docker source: {source}")
            output = destination / target.removeprefix("./")
            if len(sources) > 1:
                output /= Path(source).name
            if path.is_dir():
                shutil.copytree(path, output)
            else:
                output.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, output)
            copied.add(source)
    return copied


class HologramAssetContractTests(unittest.TestCase):
    def test_both_staged_servers_serve_exact_assets_without_checkout(self):
        for label, context in (("repository", ROOT), ("flattened_space", ROOT / "space")):
            with self.subTest(context=label), tempfile.TemporaryDirectory() as directory:
                stage = Path(directory)
                copied = stage_docker_payload(context, stage)
                expected = {"server.py", "index.html", *ASSETS}
                if context == ROOT:
                    expected = {"server.py", "szl_space_brain.py", *(f"space/{name}" for name in ("index.html", *ASSETS))}
                self.assertEqual(copied, expected)
                probe = r'''
from http.client import HTTPConnection
import json
from pathlib import Path
import threading
import server

root = Path.cwd()
assert Path(server.__file__).parent == root
assert not (root / "space").exists()
expected_assets = {
    "/szl-holo-v2.css": "text/css; charset=utf-8",
    "/szl-responsive-v3.css": "text/css; charset=utf-8",
    "/szl-holo-v2.js": "text/javascript; charset=utf-8",
}
assert server.ASSETS == expected_assets
httpd = server.ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
thread = threading.Thread(target=httpd.serve_forever)
thread.start()
def request(method, path):
    connection = HTTPConnection("127.0.0.1", httpd.server_port, timeout=10)
    connection.request(method, path)
    response = connection.getresponse()
    result = response.status, response.getheader("Content-Type"), response.read()
    connection.close()
    return result
try:
    for path, mime in expected_assets.items():
        name = path[1:]
        status, actual_mime, body = request("GET", path)
        assert (status, actual_mime) == (200, mime), (path, status, actual_mime)
        assert body == (root / name).read_bytes(), path
        assert request("HEAD", path) == (200, mime, b""), path
    for path in ("/szl-holo-v2.css?v=1", "/szl-holo-v2.js/"):
        status, actual_mime, body = request("GET", path)
        assert (status, actual_mime) == (200, "text/css; charset=utf-8" if path.endswith("?v=1") else "text/javascript; charset=utf-8"), path
        assert body == (root / path.split("?", 1)[0].rstrip("/").removeprefix("/")).read_bytes(), path
    for path in ("/api/estate?v=1", "/api/cells/"):
        status, actual_mime, body = request("GET", path)
        assert (status, actual_mime) == (200, "application/json"), path
        expected = server.ESTATE if path.startswith("/api/estate") else server.CELLS
        assert json.loads(body) == expected, path
    for path in ("/../server.py", "/%2e%2e/server.py", "/szl-holo-v2.js/extra"):
        for method in ("GET", "HEAD"):
            assert request(method, path)[0] == 404, (method, path)
    (root / "szl-responsive-v3.css").unlink()
    for method in ("GET", "HEAD"):
        assert request(method, "/szl-responsive-v3.css")[0] == 503, method
finally:
    httpd.shutdown()
    httpd.server_close()
    thread.join(timeout=10)
assert not thread.is_alive()
print("STAGED_ASSET_CONTRACT_OK")
'''
                env = dict(os.environ)
                env.pop("PYTHONPATH", None)
                result = subprocess.run(
                    [sys.executable, "-B", "-c", probe],
                    cwd=stage,
                    env=env,
                    capture_output=True,
                    text=True,
                    timeout=30,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout.strip().splitlines()[-1], "STAGED_ASSET_CONTRACT_OK")


if __name__ == "__main__":
    unittest.main()

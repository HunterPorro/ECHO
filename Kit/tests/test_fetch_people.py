import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import fetch_people  # noqa: E402

CAT = {"repo": "o/r", "commit": "abc",
       "avatars": {"Ann": {"path": "A/Ann", "female": True, "roles": ["guest"]}},
       "animations": {"dir": "An", "male": [], "female": ["f_idle"]}}
FILES = {"LICENSE.md": b"MIT", "A/Ann/Export/Ann.fbx": b"mesh", "A/Ann/Textures/f001_body_color.tga": b"tex",
         "An/f_idle.max.fbx": b"anim"}


class FakeHttp:
    def __init__(self):
        self.gets = []

    def json(self, url):
        return {"tree": [{"path": p, "type": "blob", "size": len(d)} for p, d in FILES.items()]}

    def get(self, url):
        self.gets.append(url)
        return FILES[url.split("/abc/", 1)[1]]


class FetchPeopleTest(unittest.TestCase):
    def test_downloads_once_and_writes_lock(self):
        with tempfile.TemporaryDirectory() as tmp:
            cat = os.path.join(tmp, "people.json")
            with open(cat, "w") as fh:
                json.dump(CAT, fh)
            http = FakeHttp()
            self.assertEqual(fetch_people.main(["--project", tmp, "--catalog", cat], http=http), 0)
            with open(os.path.join(tmp, "RawAssets", "people.lock.json")) as fh:
                lock = json.load(fh)
            self.assertEqual(lock["avatars"]["Ann"]["textures"],
                             {"body_color": "people/Ann/f001_body_color.tga"})
            self.assertEqual(lock["animations"]["female"], ["people/anims/f_idle.fbx"])
            self.assertTrue(os.path.exists(os.path.join(tmp, "RawAssets", "people", "LICENSE-Rocketbox.md")))
            first = len(http.gets)
            fetch_people.main(["--project", tmp, "--catalog", cat], http=http)
            self.assertEqual(len(http.gets), first)     # everything was already there


if __name__ == "__main__":
    unittest.main()

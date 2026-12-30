import base64
import re
import unittest
from backend.config import ROOT
from backend.utils import ApiError
from backend.utils.avatar import AVATAR_ICONS, MAX_AVATAR, avatar_value


def data_url(content, kind="jpeg"):
    return f"data:image/{kind};base64," + base64.b64encode(content).decode()


class AvatarTests(unittest.TestCase):
    def test_accepts_default_icons_and_photos(self):
        self.assertIsNone(avatar_value(None))
        self.assertIsNone(avatar_value("default"))
        self.assertEqual(avatar_value("icon:thor"), "icon:thor")
        for photo in (data_url(b"\xff\xd8\xff123"), data_url(b"\x89PNG\r\n\x1a\n123", "png")):
            self.assertEqual(avatar_value(photo), photo)

    def test_rejects_other_values(self):
        for value in (5, "icon:unknown", "https://example.test/a.png", data_url(b"<svg/>", "svg+xml"),
                      data_url(b"not a jpeg"), "data:image/jpeg;base64,/9j/A", data_url(b"\xff\xd8\xff" + bytes(MAX_AVATAR))):
            with self.assertRaises(ApiError):
                avatar_value(value)

    def test_icon_names_match_frontend(self):
        source = (ROOT / "frontend/js/avatars.js").read_text(encoding="utf-8")
        entries = dict(re.findall(r"^  (\w+):\['.*'([^']+)'\]", source, re.M))
        self.assertEqual(set(entries), AVATAR_ICONS)
        self.assertIn(re.search(r"defaultAvatar='(\w+)'", source)[1], AVATAR_ICONS)
        for file in entries.values():
            self.assertTrue((ROOT / "frontend/assets/avatars" / file).is_file(), file)


if __name__ == "__main__":
    unittest.main()

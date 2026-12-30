"""Avatar values: NULL (default), "icon:<name>" or a small image data URL."""
import base64
import binascii
import re
from backend.utils.validation import ApiError

# Keep in step with the avatars listed in frontend/js/avatars.js.
AVATAR_ICONS = {"captain", "ironman", "thor", "hulk", "spiderman", "doom"}
# The browser shrinks photos before sending them; requests are limited to 64 KB.
MAX_AVATAR = 60000
SIGNATURES = {"jpeg": b"\xff\xd8\xff", "png": b"\x89PNG\r\n\x1a\n"}


def avatar_value(value):
    if value in (None, "", "default"):
        return None
    if not isinstance(value, str):
        raise ApiError("Choose a valid avatar.")
    if value.startswith("icon:"):
        if value[5:] not in AVATAR_ICONS:
            raise ApiError("Choose an avatar from the list.")
        return value
    if len(value) > MAX_AVATAR:
        raise ApiError("This image is too large. Choose a smaller one.")
    match = re.fullmatch(r"data:image/(jpeg|png);base64,([A-Za-z0-9+/]+={0,2})", value)
    if not match:
        raise ApiError("Upload a JPG or PNG image.")
    try:
        content = base64.b64decode(match[2], validate=True)
    except binascii.Error:
        raise ApiError("This image could not be read.")
    if not content.startswith(SIGNATURES[match[1]]):
        raise ApiError("This image could not be read.")
    return value

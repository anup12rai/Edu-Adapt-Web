from http.cookies import SimpleCookie


def session_token(cookie_header):
    cookies = SimpleCookie()
    cookies.load(cookie_header or "")
    return cookies["eduadapt"].value if "eduadapt" in cookies else ""

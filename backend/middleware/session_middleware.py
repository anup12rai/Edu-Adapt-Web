from http.cookies import SimpleCookie


def read_session(header):
    cookies = SimpleCookie()
    cookies.load(header or "")
    return cookies["eduadapt"].value if "eduadapt" in cookies else ""

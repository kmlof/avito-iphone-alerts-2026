from urllib.request import urlopen
from urllib.error import HTTPError, URLError

URL = "https://www.avito.ru/all/telefony/mobile-ASgBAgICAUSwwQ2I_Dc"

try:
    with urlopen(URL, timeout=15) as response:
        page = response.read(150_000)

        print(f"HTTP_STATUS={response.status}")
        print(f"CONTENT_TYPE={response.headers.get('Content-Type')}")
        print(f"PAGE_SIZE={len(page)}")
        print(f"IS_HTML={b'<html' in page.lower()}")

except HTTPError as error:
    print(f"HTTP_STATUS={error.code}")
    print("Avito returned an HTTP error.")

except URLError as error:
    print(f"NETWORK_ERROR={error.reason}")

except TimeoutError:
    print("NETWORK_ERROR=timeout")

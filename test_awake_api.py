import requests

API_URL = "https://b.jw-cdn.org/apis/pub-media/GETPUBMEDIALINKS"

LANGUAGES = {
    "E": "English",
    "F": "French",
    "X": "German",
}

print("Awake! API Test")
print("English + French + German")
print()

for lang_code, lang_name in LANGUAGES.items():
    print(f"Testing Awake! — {lang_name}")
    print("Searching JW.org for available issues...")

    found = []

    # Search two years back through one year forward.
    for year in range(2024, 2028):
        for month in range(1, 13):
            issue = f"{year}{month:02d}"

            params = {
                "issue": issue,
                "output": "json",
                "pub": "g",
                "fileformat": "MP3",
                "alllangs": "0",
                "langwritten": lang_code,
                "txtCMSLang": lang_code,
            }

            try:
                response = requests.get(API_URL, params=params, timeout=30)

                if response.status_code in (400, 404):
                    continue

                response.raise_for_status()
                data = response.json()

                media = data.get("media", [])

                if media:
                    mp3_count = sum(
                        1 for item in media
                        if item.get("fileformat") == "MP3"
                    )

                    if mp3_count:
                        found.append((
                            issue,
                            data.get("pubName"),
                            data.get("formattedDate"),
                            mp3_count
                        ))

            except requests.RequestException as e:
                print(f"  Error checking {issue}: {e}")

    if found:
        print()
        for issue, pub_name, formatted_date, mp3_count in found:
            print(
                f"  Found {issue}: "
                f"{formatted_date} "
                f"({mp3_count} MP3 files)"
            )

        print()
        latest = max(found, key=lambda x: x[0])
        print(f"Newest issue: {latest[0]}")
        print(f"Publication: {latest[1]}")
        print(f"Date: {latest[2]}")
        print(f"MP3 tracks: {latest[3]}")
    else:
        print("  No Awake! issues found.")

    print()

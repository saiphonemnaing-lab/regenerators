import os, requests
KEY = os.environ["CIMIS_APP_KEY"]
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
                    "(KHTML, like Gecko) Chrome/130.0 Safari/537.36",
      "Accept": "application/json"}
new = "https://et.water.ca.gov/StationWeb/GetDataByStationNumber"
old = "https://et.water.ca.gov/api/data"
items = "day-air-tmp-max,day-air-tmp-min"
base = dict(startDate="2026-01-01", endDate="2026-01-03", unitOfMeasure="E")
newp = dict(base, stationNbrs="6", isHourly="false", dataItems=items)

tests = {
    "A new, key param, browser UA":  (new, dict(newp, appKey=KEY), UA),
    "B new, key header, browser UA": (new, newp, {**UA, "appKey": KEY}),
    "C new, no key, browser UA":     (new, newp, UA),
    "D old, key param, browser UA":  (old, dict(base, targets="6", dataItems=items, appKey=KEY), UA),
}
for name, (url, params, hdr) in tests.items():
    r = requests.get(url, params=params, headers=hdr, timeout=60)
    print(name, "->", r.status_code, r.headers.get("Content-Type"),
          "|", r.text[:150].replace(KEY, "<KEY>"))
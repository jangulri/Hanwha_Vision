#!/usr/bin/env python3
"""NVD / CVE.org 에서 한화비전 관련 CVE를 다시 수집해 data/ 를 갱신한다.

classification.csv 에 아직 없는 새 후보는 출력만 한다 (오탐이 섞이므로 수동 확인 후 추가).
"""
import csv
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
NVD = "https://services.nvd.nist.gov/rest/json/cves/2.0"
HANWHA_CNA = "fc9afe74-3f80-4fb7-a313-e6f036a89882"
# 검토 후 제외한 CVE (한화 제품 아님 등)
EXCLUDE = {
    "CVE-2026-20801",  # Gallagher 의 Hanwha VMS 연동 모듈 (서드파티)
}

QUERIES = [f"sourceIdentifier={HANWHA_CNA}", "virtualMatchString=cpe:2.3:*:hanwhavision"] + [
    "keywordSearch=" + urllib.parse.quote(k)
    for k in ["Hanwha", "Hanwha Techwin", "Techwin", "Wisenet", "SmartCam", "SmartViewer", "Samsung camera",
              "Samsung DVR", "Samsung NVR", "Samsung web viewer", "iPOLiS", "Smart Security Manager", "SRN-", "SHR-"]
]
RELEVANT = re.compile(
    r"hanwha|hanwah|techwin|wisenet|smartcam|smartviewer|ipolis|samsung.{0,40}(camera|dvr|nvr|viewer|srn|snh|shr|cctv)"
    r"|\b(SNH|SRN|XRN|QRN|PRN|HRX|SHR|XNV|XND|XNO|XNP|QNV|QND|QNO|PNM|PNV|PND|PNO|ANE|ANV|ANO|LNV|LND|LNO)-[0-9A-Z]", re.I)


def get(url):
    with urllib.request.urlopen(url, timeout=60) as r:
        return json.load(r)


def main():
    known = json.loads((DATA / "nvd_cves.json").read_text())
    with open(DATA / "classification.csv", encoding="utf-8") as f:
        classified = {r["id"] for r in csv.DictReader(f)}

    found = {}
    for q in QUERIES:
        d = get(f"{NVD}?{q}&resultsPerPage=2000")
        for v in d.get("vulnerabilities", []):
            c = v["cve"]
            if c["sourceIdentifier"] == HANWHA_CNA or c["id"] in known or RELEVANT.search(c["descriptions"][0]["value"]):
                found[c["id"]] = c
        print(f"{q}: {d.get('totalResults')}")
        time.sleep(7)  # NVD 비인증 rate limit

    # 이미 분류된 CVE 는 최신 NVD 데이터로 갱신
    for cid in classified:
        if cid in found:
            known[cid] = found[cid]
    (DATA / "nvd_cves.json").write_text(json.dumps(dict(sorted(known.items())), indent=1))

    (DATA / "cveorg").mkdir(exist_ok=True)
    for cid in sorted(known):
        try:
            (DATA / "cveorg" / f"{cid}.json").write_text(json.dumps(get(f"https://cveawg.mitre.org/api/cve/{cid}")))
        except Exception as e:
            print(f"CVE.org {cid}: {e}")

    new = sorted(set(found) - classified - EXCLUDE)
    if new:
        print(f"\n새 후보 {len(new)}건 (확인 후 classification.csv 추가 + nvd_cves.json 에 반영됨):")
        for cid in new:
            known[cid] = found[cid]
            print(f"  {cid}  {found[cid]['descriptions'][0]['value'][:120]}")
        (DATA / "nvd_cves.json").write_text(json.dumps(dict(sorted(known.items())), indent=1))
    else:
        print("\n새 CVE 없음")


if __name__ == "__main__":
    main()

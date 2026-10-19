#!/usr/bin/env python3
"""data/ 의 NVD 원본 + classification.csv 를 합쳐 Markdown/CSV 문서를 생성한다."""
import csv
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

DEVICE_ORDER = ["IP Camera", "NVR", "DVR", "SmartCam", "Client SW"]
DEVICE_KO = {
    "IP Camera": "IP 카메라 (Wisenet A/Q/P/X/L/K 시리즈)",
    "NVR": "NVR (SRN/XRN)",
    "DVR": "DVR (SHR/SRD/HRD/HRX)",
    "SmartCam": "SmartCam (가정용 SNH)",
    "Client SW": "클라이언트 SW / VMS / 툴",
}
CAT_ORDER = ["Web", "System/Firmware", "Network/Protocol", "Auth/Credential", "Crypto", "Client SW", "Cloud", "Third-party"]
CAT_KO = {
    "Web": "웹 (웹 UI / CGI / HTTP 서버)",
    "System/Firmware": "시스템 / 펌웨어",
    "Network/Protocol": "네트워크 서비스 / 프로토콜",
    "Auth/Credential": "인증 / 계정 / 권한",
    "Crypto": "암호화 / 인증서 / 키",
    "Client SW": "클라이언트 SW (ActiveX, SSM 등)",
    "Cloud": "클라우드",
    "Third-party": "외부 부품 (서드파티 SDK / 라이브러리)",
}


def cvss(c):
    for k in ["cvssMetricV40", "cvssMetricV31", "cvssMetricV30", "cvssMetricV2"]:
        for x in c.get("metrics", {}).get(k, []):
            d = x["cvssData"]
            sev = d.get("baseSeverity") or x.get("baseSeverity", "")
            return d.get("baseScore"), sev, d.get("version")
    return None, "", ""


def cwes(c):
    return sorted({d["value"] for w in c.get("weaknesses", []) for d in w["description"]} - {"NVD-CWE-Other", "NVD-CWE-noinfo"})


def models(cve_id, c):
    """NVD CPE(hardware) + CVE.org affected 에서 모델명을 뽑는다."""
    out = set()
    for cf in c.get("configurations", []):
        for nd in cf["nodes"]:
            for n in nd["cpeMatch"]:
                p = n["criteria"].split(":")
                if p[2] == "h" and p[4] != "dvr":  # 'dvr' 은 모델 미지정 CPE
                    out.add(re.sub(r"^DVR_SHR(\d+)", r"SHR-\1", p[4].upper()))
    adv = json.loads((DATA / "advisory_models.json").read_text()).get(cve_id)
    if adv:
        out.update(adv["models"])
    rec = DATA / "cveorg" / f"{cve_id}.json"
    if rec.exists():
        for a in json.loads(rec.read_text())["containers"]["cna"].get("affected", []):
            prod = a.get("product", "")
            if re.fullmatch(r"[A-Z]{2,4}-[A-Z0-9]+[A-Z0-9-]*", prod):
                out.add(prod)
    return sorted(out)


def series(model):
    return model.split("-")[0]


def load():
    nvd = json.loads((DATA / "nvd_cves.json").read_text())
    rows = []
    with open(DATA / "classification.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            c = nvd[r["id"]]
            score, sev, ver = cvss(c)
            r.update(
                published=c["published"][:10],
                score=score,
                severity=sev,
                cvss_ver=ver,
                cwe=", ".join(cwes(c)),
                models=models(r["id"], c),
                description=c["descriptions"][0]["value"].strip(),
            )
            rows.append(r)
    missing = set(nvd) - {r["id"] for r in rows}
    if missing:
        raise SystemExit(f"classification.csv 에 분류 안 된 CVE: {sorted(missing)}")
    return sorted(rows, key=lambda r: r["id"], reverse=True)


def link(cid):
    return f"[{cid}](https://nvd.nist.gov/vuln/detail/{cid})"


def sev_cell(r):
    return f"{r['score']} {r['severity']}" if r["score"] is not None else "-"


def table(rows, cols):
    head = {"id": "CVE", "published": "공개일", "sev": "CVSS", "device": "장비", "product": "제품/모델", "category": "분류",
            "vuln_type": "유형", "cwe": "CWE", "summary_ko": "요약"}
    lines = ["| " + " | ".join(head[c] for c in cols) + " |", "|" + "---|" * len(cols)]
    for r in rows:
        cells = []
        for c in cols:
            v = link(r["id"]) if c == "id" else sev_cell(r) if c == "sev" else str(r[c])
            cells.append(v.replace("|", "\\|"))
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def grouped(rows, key, order, names, cols):
    out = []
    for k in order:
        g = [r for r in rows if r[key] == k]
        if g:
            out += [f"## {names[k]} — {len(g)}건", "", table(g, cols), ""]
    return "\n".join(out)


def counts_matrix(rows):
    m = defaultdict(int)
    for r in rows:
        m[(r["device"], r["category"])] += 1
    cats = [c for c in CAT_ORDER if any(r["category"] == c for r in rows)]
    lines = ["| 장비 \\ 분류 | " + " | ".join(cats) + " | 합계 |", "|" + "---|" * (len(cats) + 2)]
    for d in DEVICE_ORDER:
        tot = sum(m[(d, c)] for c in cats)
        lines.append(f"| {d} | " + " | ".join(str(m[(d, c)] or "") for c in cats) + f" | **{tot}** |")
    lines.append("| **합계** | " + " | ".join(f"**{sum(m[(d, c)] for d in DEVICE_ORDER)}**" for c in cats) + f" | **{len(rows)}** |")
    return "\n".join(lines)


def main():
    rows = load()
    all_cols = ["id", "published", "sev", "device", "product", "category", "vuln_type", "summary_ko"]

    (ROOT / "by-device.md").write_text(
        "# 장비(카메라/레코더)별 CVE\n\n[← README](README.md)\n\n"
        + grouped(rows, "device", DEVICE_ORDER, DEVICE_KO, ["id", "published", "sev", "product", "category", "vuln_type", "summary_ko"]),
        encoding="utf-8")

    (ROOT / "by-category.md").write_text(
        "# 취약점 분류(웹/시스템/네트워크...)별 CVE\n\n[← README](README.md)\n\n"
        + grouped(rows, "category", CAT_ORDER, CAT_KO, ["id", "published", "sev", "device", "product", "vuln_type", "summary_ko"]),
        encoding="utf-8")

    # 모델 시리즈 → CVE 인덱스
    by_series = defaultdict(lambda: defaultdict(set))
    for r in rows:
        for mdl in r["models"]:
            by_series[series(mdl)][mdl].add(r["id"])
    lines = ["# 모델별 CVE 인덱스", "", "[← README](README.md)", "",
             "NVD CPE(hardware) 및 CVE.org `affected` 항목 기준. 영향 모델이 명시되지 않은 CVE는 여기 안 나올 수 있으니 [by-device.md](by-device.md) 도 같이 확인.", "",
             "| 시리즈 | 모델 수 | 관련 CVE |", "|---|---|---|"]
    for s in sorted(by_series):
        ids = sorted(set().union(*by_series[s].values()), reverse=True)
        lines.append(f"| [{s}](#{s.lower()}) | {len(by_series[s])} | {', '.join(ids)} |")
    for s in sorted(by_series):
        lines += ["", f"## {s}", "", "| 모델 | CVE |", "|---|---|"]
        for mdl in sorted(by_series[s]):
            lines.append(f"| {mdl} | {', '.join(sorted(by_series[s][mdl], reverse=True))} |")
    (ROOT / "by-model.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    with open(ROOT / "cves.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["id", "published", "cvss", "severity", "cvss_version", "device", "product", "category", "vuln_type", "cwe", "summary_ko", "affected_models", "description"])
        for r in rows:
            w.writerow([r["id"], r["published"], r["score"], r["severity"], r["cvss_ver"], r["device"], r["product"], r["category"],
                        r["vuln_type"], r["cwe"], r["summary_ko"], " ".join(r["models"]), r["description"]])

    readme = f"""# Hanwha Vision (구 Samsung Techwin / Hanwha Techwin) CVE 모음

한화비전 카메라·레코더·관련 SW의 공개 CVE를 모아 장비별 / 취약점 분류별로 정리한 저장소.

- 총 **{len(rows)}건** (최신 공개일: {max(r['published'] for r in rows)})
- 출처: [NVD API 2.0](https://nvd.nist.gov/developers/vulnerabilities), [CVE.org](https://www.cve.org/) (Hanwha Vision CNA 레코드), [Hanwha Vision 보안 공지](https://www.hanwhavision.com/global/support/cybersecurity) ([RSS](https://www.hanwhavision.com/global/support/cybersecurity/rss.xml))
- 브랜드 변천: Samsung Techwin → Hanwha Techwin (2015) → Hanwha Vision (2023). 제품 브랜드는 Wisenet.

## 문서

| 파일 | 내용 |
|---|---|
| [by-device.md](by-device.md) | 장비별 (IP 카메라 / NVR / DVR / SmartCam / 클라이언트 SW) |
| [by-category.md](by-category.md) | 취약점 분류별 (웹 / 시스템·펌웨어 / 네트워크 / 인증 / 암호화 / 클라이언트 SW / 클라우드) |
| [by-model.md](by-model.md) | 모델 시리즈·모델명 → CVE 인덱스 |
| [cves.csv](cves.csv) | 전체 데이터 (엑셀용, 영향 모델 목록·원문 설명 포함) |
| `data/` | NVD 원본(`nvd_cves.json`), CVE.org 레코드(`cveorg/`), 수동 분류표(`classification.csv`), 공지 기준 영향 모델(`advisory_models.json`) |

## 요약 (장비 × 분류)

{counts_matrix(rows)}

## 전체 목록 (CVE ID 역순)

{table(rows, all_cols)}

## 갱신 방법

```bash
python3 scripts/fetch.py   # NVD/CVE.org 에서 다시 수집, 새 후보 CVE 출력
# 새 CVE가 있으면 data/classification.csv 에 한 줄 추가
python3 scripts/build.py   # README / by-*.md / cves.csv 재생성
```

## 분류 기준

- **Web**: 장비 웹 UI, CGI, HTTP 서버에서 발생 (XSS, 명령 주입, 웹 요청으로 인한 BOF/DoS 포함)
- **System/Firmware**: 펌웨어 업데이트, OS/파일시스템, 온디바이스 앱(Wave 등)
- **Network/Protocol**: 디스커버리(WS-Discovery 등), 평문 통신 등 웹 외 네트워크 서비스
- **Auth/Credential**: 인증 우회, 계정·해시 노출, 권한 관리
- **Crypto**: 하드코딩 키, 취약한 펌웨어/파일 암호화, 인증서 검증 누락
- **Client SW**: PC용 뷰어·관리툴(SmartViewer, iPOLiS Device Manager, SSM, Device Manager) 및 VMS 연동
- **Cloud**: SmartCam 클라우드 서비스
- **Third-party**: 한화 제품에 포함된 외부 SDK/라이브러리 취약점 중 제조사가 영향 있다고 공지한 것 (ThroughTek P2P SDK, Apache ActiveMQ). 영향 모델은 `data/advisory_models.json`

> 분류·요약은 수동 작성이라 오류가 있을 수 있음. 정확한 영향 버전/패치는 각 CVE 링크와 제조사 리포트 확인.
"""
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    print(f"{len(rows)} CVEs -> README.md by-device.md by-category.md by-model.md cves.csv")


if __name__ == "__main__":
    main()

# Hanwha Vision (구 Samsung Techwin / Hanwha Techwin) CVE 모음

한화비전 카메라·레코더·관련 SW의 공개 CVE를 모아 장비별 / 취약점 분류별로 정리한 저장소.

- 총 **58건** (최신 공개일: 2026-04-28)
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

| 장비 \ 분류 | Web | System/Firmware | Network/Protocol | Auth/Credential | Crypto | Client SW | Cloud | Third-party | 합계 |
|---|---|---|---|---|---|---|---|---|---|
| IP Camera | 9 | 1 | 1 | 1 | 1 |  |  |  | **13** |
| NVR | 9 | 1 |  | 2 | 2 |  |  | 2 | **16** |
| DVR | 4 |  |  | 2 | 1 |  |  |  | **7** |
| SmartCam | 1 | 4 | 1 | 2 |  |  | 2 |  | **10** |
| Client SW |  |  |  |  | 1 | 10 |  | 1 | **12** |
| **합계** | **23** | **6** | **2** | **7** | **5** | **10** | **2** | **3** | **58** |

## 전체 목록 (CVE ID 역순)

| CVE | 공개일 | CVSS | 장비 | 제품/모델 | 분류 | 유형 | 요약 |
|---|---|---|---|---|---|---|---|
| [CVE-2025-8075](https://nvd.nist.gov/vuln/detail/CVE-2025-8075) | 2025-12-26 | 5.8 MEDIUM | IP Camera | QNV-C8012 < 2.22.05 등 다수 | Web | XSS | XML 요청 메시지 검증 미흡 → XSS |
| [CVE-2025-52601](https://nvd.nist.gov/vuln/detail/CVE-2025-52601) | 2025-12-26 | 6.3 MEDIUM | Client SW | Device Manager < 2.9.3.1 | Crypto | Hardcoded Key | 민감정보 암호화 키 하드코딩 |
| [CVE-2025-52600](https://nvd.nist.gov/vuln/detail/CVE-2025-52600) | 2025-12-26 | 5.2 MEDIUM | IP Camera | QNV-C8012 < 2.22.05 등 다수 | Web | Improper Input Validation | 영상 분석 기능 입력 검증 미흡 → 사용자 PC에서 명령 실행 |
| [CVE-2025-52599](https://nvd.nist.gov/vuln/detail/CVE-2025-52599) | 2025-12-26 | 6.3 MEDIUM | IP Camera | QNV-C8012 < 2.22.05 등 다수 | Auth/Credential | Improper Privilege Mgmt | 게스트 계정 권한 관리 미흡 |
| [CVE-2025-52598](https://nvd.nist.gov/vuln/detail/CVE-2025-52598) | 2025-12-26 | 6.3 MEDIUM | IP Camera | QNV-C8012 < 2.22.05 등 다수 | Crypto | Missing Cert Validation | 카메라 클라이언트 서비스의 인증서 검증 누락 |
| [CVE-2024-54013](https://nvd.nist.gov/vuln/detail/CVE-2024-54013) | 2026-04-28 | 8.7 HIGH | IP Camera | QND-8080R < 2.24.00 등 다수 | Web | Access Control Bypass | 웹 서버 요청 처리 결함 → 보호된 기능 접근 |
| [CVE-2024-54012](https://nvd.nist.gov/vuln/detail/CVE-2024-54012) | 2026-04-28 | 8.5 HIGH | IP Camera | QND-8080R < 2.24.00 등 다수 | Web | Command Injection | 입력 검증 미흡 → 장치에서 명령 실행 |
| [CVE-2024-54011](https://nvd.nist.gov/vuln/detail/CVE-2024-54011) | 2026-04-28 | 5.3 MEDIUM | IP Camera | QND-8080R < 2.24.00 등 다수 | Web | DoS | 특정 요청 데이터 처리 미흡 → 서비스 중단 |
| [CVE-2024-41887](https://nvd.nist.gov/vuln/detail/CVE-2024-41887) | 2024-12-24 | 5.1 MEDIUM | NVR | XRN-420S <= 5.01.62 | System/Firmware | Path Traversal | 상위 디렉터리에 로그 파일 생성 → 파일 손상 |
| [CVE-2024-41886](https://nvd.nist.gov/vuln/detail/CVE-2024-41886) | 2024-12-24 | 6.9 MEDIUM | NVR | XRN-420S <= 5.01.62 | Web | Improper Input Validation → DoS | URL 입력 파라미터 변조 데이터 → 재부팅 |
| [CVE-2024-41885](https://nvd.nist.gov/vuln/detail/CVE-2024-41885) | 2024-12-24 | 5.6 MEDIUM | NVR | XRN-420S <= 5.01.62 | Crypto | Hardcoded Key Seed | 암호화 키 시드 문자열 하드코딩 |
| [CVE-2024-41884](https://nvd.nist.gov/vuln/detail/CVE-2024-41884) | 2024-12-24 | 6.9 MEDIUM | NVR | XRN-420S <= 5.01.62 | Web | NULL Pointer Dereference | 특정 URL 파라미터 누락 → NULL 참조/재부팅 |
| [CVE-2024-41883](https://nvd.nist.gov/vuln/detail/CVE-2024-41883) | 2024-12-24 | 6.9 MEDIUM | NVR | XRN-420S <= 5.01.62 | Web | NULL Pointer Dereference | 특정 URL 파라미터 특수값 → NULL 참조/재부팅 |
| [CVE-2024-41882](https://nvd.nist.gov/vuln/detail/CVE-2024-41882) | 2024-12-24 | 6.9 MEDIUM | NVR | XRN-420S <= 5.01.62 | Web | Stack BOF | URL 파라미터 대용량 입력 → 스택 오버플로/재부팅 |
| [CVE-2023-6116](https://nvd.nist.gov/vuln/detail/CVE-2023-6116) | 2024-04-26 | 8.9 HIGH | NVR | XRN-420S <= 5.01.52 | Web | RCE | HTTP 요청 패킷 주입으로 임의 코드 실행 |
| [CVE-2023-6096](https://nvd.nist.gov/vuln/detail/CVE-2023-6096) | 2024-04-26 | 7.4 HIGH | DVR | HRX-1620 <= 3.05.62 | Crypto | Broken Firmware Encryption | 펌웨어 암호화 로직 취약 → 복호화 가능 |
| [CVE-2023-6095](https://nvd.nist.gov/vuln/detail/CVE-2023-6095) | 2024-04-26 | 8.9 HIGH | DVR | HRX-1620 <= 3.05.62 | Web | RCE (HTTP Header Injection) | 악성 HTTP 헤더 주입으로 임의 코드 실행 |
| [CVE-2023-5747](https://nvd.nist.gov/vuln/detail/CVE-2023-5747) | 2023-11-13 | 7.2 HIGH | IP Camera | PNO-A6081R / PNV-A6081R (Wave on camera) | System/Firmware | Command Injection | 카메라 내 Wave 서버 설치 과정 명령 주입 → RCE |
| [CVE-2023-5038](https://nvd.nist.gov/vuln/detail/CVE-2023-5038) | 2024-06-25 | 8.7 HIGH | IP Camera | A/Q/PNM 시리즈 (< 1.41.16, < 2.22.00) | Web | DoS | 조작된 URL로 웹 관리 페이지 접근 불가 (재부팅 필요) |
| [CVE-2023-5037](https://nvd.nist.gov/vuln/detail/CVE-2023-5037) | 2023-11-13 | 7.1 HIGH | IP Camera | A/Q/PNM 시리즈 (< 1.41.16, < 2.22.00) | Web | Command Injection | 인증 후 요청 패킷 조작으로 명령 주입 |
| [CVE-2023-46604](https://nvd.nist.gov/vuln/detail/CVE-2023-46604) | 2023-10-27 | 10.0 CRITICAL | Client SW | SSM/SSM Appliance <= 2.14.00, MGS Appliance <= 1.01.02 (Apache ActiveMQ 5.16.4) | Third-party | Deserialization → RCE | 번들 ActiveMQ OpenWire 무인증 RCE (랜섬웨어 악용 사례 공지) |
| [CVE-2023-31996](https://nvd.nist.gov/vuln/detail/CVE-2023-31996) | 2023-05-23 | 8.8 HIGH | IP Camera | ANE-L7012R 1.41.01 등 다수 | Web | Command Injection | NAS 저장소 테스트 기능의 특수문자 미필터링 |
| [CVE-2023-31995](https://nvd.nist.gov/vuln/detail/CVE-2023-31995) | 2023-05-23 | 5.4 MEDIUM | IP Camera | ANE-L7012R 1.41.01 등 다수 | Web | XSS | 웹 UI XSS |
| [CVE-2023-31994](https://nvd.nist.gov/vuln/detail/CVE-2023-31994) | 2023-05-23 | 5.3 MEDIUM | IP Camera | ANE-L7012R / XNV-9082R 등 다수 | Network/Protocol | DoS | WS-Discovery/자체 디스커버리 서비스에 빈 UDP 패킷 → 서비스 중단 |
| [CVE-2021-32934](https://nvd.nist.gov/vuln/detail/CVE-2021-32934) | 2022-05-19 | 9.1 CRITICAL | NVR | XRN/QRN/LRN/HRX/PRN 다수 (ThroughTek Kalay P2P SDK, 2021-09 공지) | Third-party | Cleartext / Info Disclosure | ThroughTek P2P SDK 통신 보호 미흡 → 영상·음성 등 민감정보 무단 접근 |
| [CVE-2021-28372](https://nvd.nist.gov/vuln/detail/CVE-2021-28372) | 2021-08-17 | 8.3 HIGH | NVR | XRN/QRN/LRN/HRX/PRN 다수 (ThroughTek Kalay P2P SDK, 2021-09 공지) | Third-party | Device Impersonation | Kalay 플랫폼 UID로 장치 사칭 → 연결 가로채기·계정 정보 탈취 |
| [CVE-2019-12223](https://nvd.nist.gov/vuln/detail/CVE-2019-12223) | 2019-09-05 | 7.5 HIGH | NVR | Hanwha SRN-472S / SRN-873S / SRN-1673S | Web | Stack BOF → DoS | 117자 초과 사용자명으로 메인 프로세스 오버플로 → 재부팅 |
| [CVE-2018-6303](https://nvd.nist.gov/vuln/detail/CVE-2018-6303) | 2018-03-13 | 7.5 HIGH | SmartCam | SmartCam SNH-V6410PN(W) | System/Firmware | DoS | 변조된 펌웨어 업로드로 서비스 거부 |
| [CVE-2018-6302](https://nvd.nist.gov/vuln/detail/CVE-2018-6302) | 2018-03-13 | 7.5 HIGH | SmartCam | SmartCam SNH-V6410PN(W) | Cloud | DoS | 클라우드 서버의 신규 카메라 등록 차단 |
| [CVE-2018-6301](https://nvd.nist.gov/vuln/detail/CVE-2018-6301) | 2018-03-13 | 7.5 HIGH | SmartCam | SmartCam SNH-V6410PN(W) | Cloud | Unauthorized Access | 클라우드를 통한 임의 카메라 접근/모니터링 |
| [CVE-2018-6300](https://nvd.nist.gov/vuln/detail/CVE-2018-6300) | 2018-03-13 | 9.8 CRITICAL | SmartCam | SmartCam SNH-V6410PN(W) | Auth/Credential | Remote Password Change | 원격 비밀번호 변경 |
| [CVE-2018-6299](https://nvd.nist.gov/vuln/detail/CVE-2018-6299) | 2018-03-13 | 9.8 CRITICAL | SmartCam | SmartCam SNH-V6410PN(W) | Auth/Credential | Auth Bypass | 인증 우회 |
| [CVE-2018-6298](https://nvd.nist.gov/vuln/detail/CVE-2018-6298) | 2018-03-13 | 9.8 CRITICAL | SmartCam | SmartCam SNH-V6410PN(W) | System/Firmware | RCE | 원격 코드 실행 |
| [CVE-2018-6297](https://nvd.nist.gov/vuln/detail/CVE-2018-6297) | 2018-03-13 | 9.8 CRITICAL | SmartCam | SmartCam SNH-V6410PN(W) | System/Firmware | Buffer Overflow | 버퍼 오버플로 |
| [CVE-2018-6296](https://nvd.nist.gov/vuln/detail/CVE-2018-6296) | 2018-03-13 | 5.3 MEDIUM | SmartCam | SmartCam SNH-V6410PN(W) | Web | Hidden Functionality | 숨겨진 웹 인터페이스 전환 기능 |
| [CVE-2018-6295](https://nvd.nist.gov/vuln/detail/CVE-2018-6295) | 2018-03-13 | 9.8 CRITICAL | SmartCam | SmartCam SNH-V6410PN(W) | Network/Protocol | Cleartext Communication | 원격 제어/통신 비암호화 |
| [CVE-2018-6294](https://nvd.nist.gov/vuln/detail/CVE-2018-6294) | 2018-03-13 | 9.8 CRITICAL | SmartCam | SmartCam SNH-V6410PN(W) | System/Firmware | Insecure Firmware Update | 펌웨어 업데이트 무결성/보안 검증 부재 |
| [CVE-2018-11689](https://nvd.nist.gov/vuln/detail/CVE-2018-11689) | 2018-06-14 | 6.1 MEDIUM | DVR | Hanwha DVR (HRD/SRD 시리즈) Web Viewer 2.17 | Web | XSS | /cgi-bin/webviewer_login_page data3 파라미터 XSS |
| [CVE-2017-7912](https://nvd.nist.gov/vuln/detail/CVE-2017-7912) | 2019-04-08 | 9.8 CRITICAL | NVR | Hanwha SRN-4000 < v2.16_170401 | Auth/Credential | Auth Bypass | 조작된 HTTP 요청/응답으로 관리자 페이지 무인증 접근 |
| [CVE-2017-5169](https://nvd.nist.gov/vuln/detail/CVE-2017-5169) | 2017-02-13 | 7.5 HIGH | Client SW | Smart Security Manager <= 1.5 | Client SW | CSRF → RCE | Redis/Apache Felix Gogo 서버 CSRF로 원격 셸 획득 |
| [CVE-2017-5168](https://nvd.nist.gov/vuln/detail/CVE-2017-5168) | 2017-02-13 | 7.5 HIGH | Client SW | Smart Security Manager <= 1.5 | Client SW | Path Traversal | ActiveMQ Broker 경로 조작으로 임의 파일 접근 → RCE 가능 |
| [CVE-2017-16524](https://nvd.nist.gov/vuln/detail/CVE-2017-16524) | 2017-11-06 | 8.8 HIGH | NVR | Samsung SRN-1670D (Web Viewer 1.0.0.193) | Web | Unrestricted File Upload → RCE | network_ssl_upload.php로 PHP 웹셸 업로드 (CVE-2015-8279와 체인) |
| [CVE-2017-14262](https://nvd.nist.gov/vuln/detail/CVE-2017-14262) | 2017-09-11 | 8.1 HIGH | NVR | Samsung SRN-1000 / SRN-1670D / SRN-470D / SRN-472S | Auth/Credential | Hash Disclosure / Pass-the-Hash | cgi-bin/main-cgi에서 admin MD5 해시 노출 후 해시로 로그인 |
| [CVE-2016-15046](https://nvd.nist.gov/vuln/detail/CVE-2016-15046) | 2025-07-25 | 8.6 HIGH | Client SW | Smart Security Manager (SSM) 1.32/1.4 | Client SW | RCE (CORS/ActiveMQ) | 번들 ActiveMQ(8161) PUT 메서드 + CORS 우회로 SYSTEM 권한 코드 실행 |
| [CVE-2015-8281](https://nvd.nist.gov/vuln/detail/CVE-2015-8281) | 2016-01-15 | 7.5 HIGH | NVR | Samsung SRN-1670D (Web Viewer 1.0.0.193) | Crypto | Weak Encryption | XOR 연산 기반 파일시스템 암호화 우회 |
| [CVE-2015-8280](https://nvd.nist.gov/vuln/detail/CVE-2015-8280) | 2016-01-15 | 7.5 HIGH | NVR | Samsung SRN-1670D (Web Viewer 1.0.0.193) | Web | Info Disclosure | 상세 오류 메시지로 계정 정보 노출 |
| [CVE-2015-8279](https://nvd.nist.gov/vuln/detail/CVE-2015-8279) | 2016-01-15 | 8.6 HIGH | NVR | Samsung SRN-1670D (Web Viewer 1.0.0.193) | Web | Arbitrary File Read | PHP 스크립트(cslog_export.php)를 통한 임의 파일 읽기 |
| [CVE-2015-8040](https://nvd.nist.gov/vuln/detail/CVE-2015-8040) | 2015-11-02 | 6.8 MEDIUM | Client SW | Samsung SmartViewer | Client SW | RCE (ActiveX) | CNC_Ctrl rtsp_getdlsendtime 인덱스 값 검증 미흡 |
| [CVE-2015-8039](https://nvd.nist.gov/vuln/detail/CVE-2015-8039) | 2015-11-02 | 6.8 MEDIUM | Client SW | Samsung SmartViewer | Client SW | RCE (ActiveX) | STWAxConfig/STWAxConfigNVR 컨트롤 신뢰할 수 없는 포인터 역참조 |
| [CVE-2015-0555](https://nvd.nist.gov/vuln/detail/CVE-2015-0555) | 2015-02-24 | 6.8 MEDIUM | Client SW | iPOLiS Device Manager 1.12.2 | Client SW | BOF (ActiveX) | XnsSdkDeviceIpInstaller.ocx Read/WriteConfigValue 버퍼 오버플로 |
| [CVE-2014-9266](https://nvd.nist.gov/vuln/detail/CVE-2014-9266) | 2014-12-08 | 6.8 MEDIUM | Client SW | Samsung SmartViewer | Client SW | RCE (ActiveX) | STWConfig ActiveX 변수 미초기화로 임의 코드 실행 |
| [CVE-2014-9265](https://nvd.nist.gov/vuln/detail/CVE-2014-9265) | 2014-12-08 | 6.8 MEDIUM | Client SW | Samsung SmartViewer | Client SW | Stack BOF (ActiveX) | CNC_Ctrl ActiveX BackupToAvi 스택 버퍼 오버플로 |
| [CVE-2014-3912](https://nvd.nist.gov/vuln/detail/CVE-2014-3912) | 2014-06-05 | 9.3 HIGH | Client SW | iPOLiS Device Manager < 1.8.7 | Client SW | Stack BOF (ActiveX) | FindConfigChildeKeyList 메서드 스택 버퍼 오버플로 |
| [CVE-2014-3911](https://nvd.nist.gov/vuln/detail/CVE-2014-3911) | 2014-06-11 | 9.3 HIGH | Client SW | iPOLiS Device Manager < 1.8.7 | Client SW | RCE (ActiveX) | XnsSdkDeviceCtrlForIpInstaller ActiveX 메서드 악용 임의 코드 실행 |
| [CVE-2013-3964](https://nvd.nist.gov/vuln/detail/CVE-2013-3964) | 2013-10-01 | 4.3 MEDIUM | DVR | Samsung DVR SHR-5162 / SHR-5082 | Web | XSS | PATH_INFO를 통한 반사형 XSS |
| [CVE-2013-3586](https://nvd.nist.gov/vuln/detail/CVE-2013-3586) | 2013-08-28 | 7.6 HIGH | DVR | Samsung DVR Web Viewer | Auth/Credential | Auth Bypass | 쿠키의 임의 SessionID 값으로 인증 우회 |
| [CVE-2013-3585](https://nvd.nist.gov/vuln/detail/CVE-2013-3585) | 2013-08-28 | 5.0 MEDIUM | DVR | Samsung DVR Web Viewer | Auth/Credential | Cleartext Credential | 웹 뷰어가 계정 정보를 평문 저장 (파일 직접 접근/사용자 설정 페이지) |
| [CVE-2008-4380](https://nvd.nist.gov/vuln/detail/CVE-2008-4380) | 2008-10-01 | 7.8 HIGH | DVR | Samsung DVR SHR-2040 | Web | DoS | 웹 인터페이스에 조작된 HTTP 요청(/x 문자) 전송 시 크래시 |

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

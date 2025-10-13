# 리디북스 검색 플러그인 for Wox 2

> 한국어 | [English](README.md)

Wox 런처에서 리디북스 도서를 직접 검색할 수 있는 플러그인입니다.

## 🚀 주요 기능

- 리디북스 도서 실시간 검색
- 다양한 콘텐츠 타입 지원 (웹툰, 도서, 웹소설, 만화)
- 상세한 도서 정보 표시:
  - 카테고리 뱃지가 포함된 제목
  - 저자 (별칭 이름 지원)
  - 출판사
  - 가격 정보 (구매/대여/무료보기)
  - 설명 (HTML을 평문으로 변환)
- 책 표지 이미지 미리보기
- 브라우저로 상세 페이지 열기
- URL 클립보드 복사
- 크로스 플랫폼 지원 (Windows, Linux, macOS)

## 📦 설치 방법

1. Wox 플러그인 디렉토리로 이동:
   - **macOS**: `~/.wox/wox-user/plugins/`
   - **Windows**: `%APPDATA%\Wox\plugins\`
   - **Linux**: `~/.config/wox/plugins/`

2. [릴리스 페이지](https://github.com/hwiorn/Wox.Plugin.Ridibooks.Search/releases)에서 최신 버전의 플러그인을 다운로드

3. ZIP 파일의 내용을 Wox 플러그인 디렉토리에 압축 해제

4. Wox 재시작

## 🔧 사용 방법

1. Wox 런처 열기 (기본값: `Alt + Space`)
2. 트리거 키워드 입력: `book` 뒤에 검색어 입력
3. 예시: `book 개인` 또는 `book 로맨스`
4. 화살표 키로 결과 탐색
5. `Enter` 키를 눌러 브라우저에서 책 페이지 열기
6. `Ctrl + Enter` 키를 눌러 책 URL을 클립보드에 복사

## 📸 스크린샷

플러그인은 다음 정보를 포함한 검색 결과를 표시합니다:
- **카테고리 뱃지**: [웹툰], [도서], [웹소설], [만화]
- **연령 등급**: 19세 이상 콘텐츠에 🔞 이모지 표시
- **책 제목**: 리디북스의 전체 제목
- **저자**: 저자 이름 (별칭이 있는 경우 별칭 사용)
- **출판사**: 출판사 이름
- **가격**: 구매/대여/무료보기 옵션
- **설명**: HTML 태그가 제거된 깔끔한 설명
- **표지 미리보기**: 책 표지 이미지 (사용 가능한 경우)

## 🛠️ 개발

### 요구사항

- Python 3.10 이상
- [uv](https://github.com/astral-sh/uv) 패키지 매니저

### 설정

```bash
# 의존성 설치
make install

# 린팅 및 타입 체크 실행
make lint

# 코드 포맷팅
make format

# 플러그인 빌드
make build

# 배포 가능한 패키지 생성
make publish
```

### 프로젝트 구조

```
.
├── src/
│   └── main.py           # 메인 플러그인 코드
├── image/
│   └── app.png           # 플러그인 아이콘
├── plugin.json           # 플러그인 메타데이터
├── pyproject.toml        # Python 프로젝트 설정
└── README.md
```

## 📝 설정

플러그인에서 수정 가능한 상수는 `src/main.py`에 있습니다:

- `RIDIBOOKS_API_URL`: 리디북스 검색 API 엔드포인트
- `SEARCH_RESULT_SIZE`: 표시할 결과 개수 (기본값: 7)
- `ADULT_EXCLUDE`: 성인 콘텐츠 필터 ("n"은 포함, "y"는 제외, 기본값: "n")

## 🤝 기여하기

기여는 언제나 환영합니다! Pull Request를 자유롭게 제출해주세요.

## 📄 라이선스

이 프로젝트는 MIT 라이선스를 따릅니다 - 자세한 내용은 [LICENSE](LICENSE) 파일을 참조하세요.

## 🙏 감사의 말

- [Wox 2](https://github.com/Wox-launcher/Wox) - 훌륭한 런처
- [리디북스](https://ridibooks.com/) - 책 콘텐츠 플랫폼

## 📧 연락처

Tim Lee - hwiorn@gmail.com

프로젝트 링크: [https://github.com/hwiorn/Wox.Plugin.Ridibooks.Search](https://github.com/hwiorn/Wox.Plugin.Ridibooks.Search)

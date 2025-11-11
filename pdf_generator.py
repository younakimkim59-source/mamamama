from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors

# PDF 파일 경로
pdf_path = "마음일기장_기획서최종_v1.pdf"

# 문서 설정
doc = SimpleDocTemplate(pdf_path, pagesize=A4, rightMargin=40, leftMargin=40, topMargin=50, bottomMargin=40)
styles = getSampleStyleSheet()
styleN = ParagraphStyle("Normal", fontSize=10, leading=14)
styleH = ParagraphStyle("Heading1", fontSize=14, leading=18, spaceAfter=10, textColor=colors.darkblue)
styleH2 = ParagraphStyle("Heading2", fontSize=12, leading=16, spaceAfter=6, textColor=colors.darkgreen)

story = []

# 제목
story.append(Paragraph("🌱 마음일기장 (웹 → 앱 전환형)", styleH))
story.append(Paragraph("정서 교류형 부모·자녀 일기 앱 | 버전 1.0 (1가족용 MVP)", styleN))
story.append(Spacer(1, 12))

# 1️⃣ 프로젝트 개요
story.append(Paragraph("1️⃣ 프로젝트 개요", styleH2))
story.append(Paragraph(
    "앱 이름: 마음일기장<br/>"
    "목적: 부모와 자녀가 하루의 감정과 생각을 글, 이모티콘, 사진으로 공유하며 정서적 교감을 형성하는 공간<br/>"
    "형태: 가족별 비공개 공간 (가족 PIN 기반 접근)<br/>"
    "구성: 부모 1명, 자녀 1명 기준 MVP", styleN))
story.append(Spacer(1, 12))

# 2️⃣ 주요 기능 요약
story.append(Paragraph("2️⃣ 주요 기능 요약", styleH2))
data = [
    ["가족 로그인", "PIN 입력", "한 가족 전용 암호로 접근"],
    ["역할 선택", "부모/자녀 버튼", "각자 고유 화면(일기 작성 위치/색 구분)"],
    ["달력 보기", "한 달 단위 일기 목록", "날짜별 대표 감정 이모티콘 표시"],
    ["일기 작성", "부모/자녀 구역 분리", "본인만 수정, 서로 댓글 가능"],
    ["감정 표현", "이모티콘 선택", "텍스트 없이 감정만 남기기 가능"],
    ["사진 첨부", "본문 아래 📎 버튼", "하루의 기록에 사진 추가"],
    ["댓글 교환", "3단 구조", "부모 ↔ 자녀 간 감정 교류"],
    ["오프라인 작성", "Firestore 캐시", "인터넷 없이 작성 가능, 자동 업로드"],
    ["백업", "JSON 다운로드", "가족별 데이터 보존 가능"],
]
table = Table(data, colWidths=[90, 90, 280])
table.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                           ("BACKGROUND", (0, 0), (-1, 0), colors.whitesmoke),
                           ("VALIGN", (0, 0), (-1, -1), "TOP")]))
story.append(table)
story.append(Spacer(1, 12))

# 3️⃣ 사용자 흐름
story.append(Paragraph("3️⃣ 사용자 흐름 (User Flow)", styleH2))
story.append(Paragraph(
    "[앱 실행] → 메인화면 (수채화 배경) → 가족 PIN 입력 → 역할선택 → 달력 화면 → 날짜 클릭 → 일기 작성 → 댓글 교류 → 저장 → 달력 복귀",
    styleN))
story.append(Spacer(1, 12))

# 4️⃣ 화면 설계
story.append(Paragraph("4️⃣ 화면 설계 요약 (UI 구조)", styleH2))
story.append(Paragraph(
    "① 메인화면: 수채화 톤 배경, 가족 PIN 입력창, 부모/자녀 버튼, '마음공간으로 들어가기' 버튼.<br/>"
    "② 달력화면: 이번 달만 표시, 날짜별 감정 이모티콘 1개.<br/>"
    "③ 일기화면: 위(자녀)·아래(부모) 영역 구분, 감정/사진/댓글/저장 기능 포함.", styleN))
story.append(Spacer(1, 12))

# 5️⃣ 감정 및 댓글 규칙
story.append(Paragraph("5️⃣ 감정 및 댓글 규칙", styleH2))
story.append(Paragraph(
    "감정 이모티콘: 동일 → 같은 이모티콘 / 다름 → 😐 / 한쪽만 선택 → 선택한 쪽 / 없음 → 🌱 기본 표시.<br/>"
    "댓글: 3단 구조 (댓글→답글→재답글), 상대방 일기엔 답글만 가능, 스티커(❤️👍🌸) 가능.",
    styleN))
story.append(Spacer(1, 12))

# 6️⃣ 오프라인 처리
story.append(Paragraph("6️⃣ 오프라인 및 동기화 처리", styleH2))
story.append(Paragraph(
    "Firestore 로컬 캐시로 임시 저장 후 연결 시 자동 업로드. "
    "상태 표시(⌛,🔄,✅,⚠️)와 상단 메시지('오프라인 작성 저장됨·자동 업로드') 제공. "
    "업로드 실패 시 재시도 버튼 활성화.", styleN))
story.append(Spacer(1, 12))

# 7️⃣ 데이터 구조
story.append(Paragraph("7️⃣ 데이터 구조 (Firestore + Storage)", styleH2))
story.append(Paragraph(
    "families/{familyId}/diaries/{date}<br/>"
    "각 문서: child, parent, comments 필드 구성.<br/>"
    "사진 경로: families/{familyId}/photos/{date}/{filename}.png",
    styleN))
story.append(Spacer(1, 12))

# 8️⃣ 기술 스택
story.append(Paragraph("8️⃣ 기술 스택", styleH2))
tech = [
    ["Frontend", "Flutter", "Web + Android 빌드"],
    ["Backend", "Firebase", "Auth, Firestore, Storage"],
    ["Hosting", "Firebase Hosting", "웹 버전 배포"],
    ["DB 구조", "Firestore (문서형)", "일기/감정/댓글 저장"],
    ["Storage", "Firebase Storage", "사진 파일 저장"],
    ["배포", "Play Console (내부 테스트)", "앱 시연 및 과제용 배포"]
]
tech_table = Table(tech, colWidths=[80, 120, 260])
tech_table.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.5, colors.grey)]))
story.append(tech_table)
story.append(Spacer(1, 12))

# 9️⃣ 개발 일정
story.append(Paragraph("9️⃣ 개발 일정", styleH2))
schedule = [
    ["D1", "Firebase 프로젝트 생성 및 연결", "1일"],
    ["D2", "메인/역할/달력 UI 설계", "1일"],
    ["D3", "일기·댓글·감정·사진 기능 구현", "2일"],
    ["D4", "오프라인 캐시 + 동기화 테스트", "1일"],
    ["D5", "Firebase Hosting 배포 및 시연", "1일"]
]
table3 = Table(schedule, colWidths=[50, 280, 100])
table3.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.5, colors.grey)]))
story.append(table3)
story.append(Spacer(1, 12))

# 10️⃣ 확장 계획
story.append(Paragraph("🔟 차후 확장 계획", styleH2))
story.append(Paragraph(
    "• 여러 가족 지원<br/>• 알림 기능(댓글 알림)<br/>• 감정 통계 그래프<br/>• Play Store 정식 등록<br/>• iOS 대응",
    styleN))
story.append(Spacer(1, 12))

# 저장
doc.build(story)
print(f"PDF 생성 완료: {pdf_path}")



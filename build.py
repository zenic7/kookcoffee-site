#!/usr/bin/env python3
"""kookcoffee.com 정적 사이트 생성기. python3 build.py 로 모든 페이지를 다시 만든다."""
import os, json

ROOT = os.path.dirname(os.path.abspath(__file__))
STORE = "https://smartstore.naver.com/kookcoffeeroasters"
SUB = STORE + "/products/13041219806"
FORM = "https://docs.google.com/forms/d/1qflHrpAakVopUHz_Ob6kJJq-a0fnHaOmWz6nIRIs2hw/viewform"
TEL = "0507-1398-7719"
MAP = "https://m.place.naver.com/restaurant/1770056361/home"

def st(detail, base=STORE):
    sep = "&" if "?" in base else "?"
    return f"{base}{sep}nt_source=kookcoffee.com&nt_medium=website&nt_detail={detail}"

def ph(text):
    """쿡이 채울 자리. 공개 전 전부 채우거나 지운다."""
    return f'<span class="ph">【쿡 보탬: {text}】</span>'

NAV = [("/about/", "쿡커피 소개"), ("/beans/", "원두"), ("/wholesale/", "납품 안내"),
       ("/coffeebar/", "커피바"), ("/guide/", "사장님 가이드"), ("/faq/", "자주 묻는 질문")]

def page(path, title, desc, body, hero=False):
    depth = path.strip("/").count("/") + (1 if path.strip("/") else 0)
    nav = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    html = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://kookcoffee.com{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://kookcoffee.com/img/og.jpg">
<meta property="og:url" content="https://kookcoffee.com{path}">
<link rel="icon" href="/img/logo.png">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<link rel="stylesheet" href="/assets/site.css">
{LDJSON if path == "/" else ""}
<script>
!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('init','1731706134552711');fbq('track','PageView');
</script>
</head>
<body>
<header class="nav"><div class="in">
  <a class="brand" href="/"><img src="/img/logo.png" alt="쿡커피로스터즈 로고">쿡커피로스터즈</a>
  <nav class="menu">{nav}<a class="shop" href="{st('nav')}">원두 구매</a><a class="cta" href="{FORM}">납품 문의</a></nav>
</div></header>
{body}
<section class="contact"><div class="in">
  <p class="kicker">CONTACT · 문의</p>
  <h2>원두 납품 문의</h2>
  <p class="lead">매장 정보, 쓰는 장비, 월 사용량을 남겨주시면 매장에 맞는 원두를 추천드립니다. 카페 오픈 전이어도 괜찮습니다.</p>
  <div class="btns">
    <a class="btn main" href="{FORM}">납품 문의서 작성 <small>FORM</small></a>
    <a class="btn ghost" href="tel:{TEL.replace('-','')}">전화 {TEL}</a>
    <a class="btn ghost" href="https://www.instagram.com/kookwon_coffee/">인스타그램 <small>@kookwon_coffee</small></a>
  </div>
</div></section>
<footer><div class="in">
  상호 쿡커피 로스터즈 · 대표 정국원 · 사업자등록번호 574-10-02624<br>
  전북특별자치도 익산시 군익로11길 5 1층 · 전화 {TEL}<br>
  <a href="{st('footer')}">스마트스토어</a> · <a href="https://www.youtube.com/@kookwon">유튜브</a> · <a href="https://www.instagram.com/kookwon_coffee/">인스타그램</a><br>
  © KOOK COFFEE ROASTERS
</div></footer>
</body>
</html>
"""
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path.strip("/") else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(html)
    return out

LDJSON = """<script type="application/ld+json">
{"@context":"https://schema.org","@type":"CafeOrCoffeeShop","name":"쿡커피로스터즈","alternateName":"KOOK Coffee Roasters","url":"https://kookcoffee.com/","image":"https://kookcoffee.com/img/store.jpg","telephone":"+82-507-1398-7719","address":{"@type":"PostalAddress","streetAddress":"군익로11길 5 1층","addressLocality":"익산시","addressRegion":"전북특별자치도","addressCountry":"KR"},"openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"09:00","closes":"17:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Saturday","opens":"10:00","closes":"16:00"}],"sameAs":["https://www.instagram.com/kookwon_coffee/","https://www.youtube.com/@kookwon","https://smartstore.naver.com/kookcoffeeroasters"]}
</script>"""

# ---------- 공통 블록 ----------
DIFF = """
<div class="grid g4">
  <div class="card"><h3><small>CLEAN CUP</small>떫거나 쓰면 보내지 않습니다</h3><p>볶은 원두는 출고 전에 컵으로 먼저 마셔 봅니다. 떫음이나 쓴맛이 나면 보내지 않습니다.</p></div>
  <div class="card"><h3><small>VISIT</small>샘플은 들고 찾아갑니다</h3><p>익산·전주·군산 매장은 샘플을 들고 찾아가 매장 머신으로 같이 내립니다. 그 밖의 지역은 화상으로 먼저 상담하고 샘플을 택배로 보내드립니다.</p></div>
  <div class="card"><h3><small>DIRECT</small>볶는 사람이 직접 관리합니다</h3><p>원두는 정국원이 직접 볶습니다. 맛이 흔들린다는 연락도 직접 받고, 원인을 같이 찾습니다.</p></div>
  <div class="card"><h3><small>DAILY</small>매일 파는 커피를 볶습니다</h3><p>납품 원두의 92%가 아메리카노와 라떼에 들어가는 블렌드입니다.</p></div>
</div>"""

SUPPORT = """
<div class="grid">
  <div class="card"><h3><small>RECIPE</small>레시피 가이드</h3><p>매장 장비에 맞춰 원두별 추출 레시피를 드립니다. 에스프레소, 필터, 라떼 메뉴까지 시작 값을 함께 잡습니다.</p></div>
  <div class="card"><h3><small>FEEDBACK</small>상시 피드백</h3><p>맛이 달라졌다 싶으면 바로 연락 주세요. 원두 문제인지, 그라인더·물·레시피 문제인지 같이 찾습니다.</p></div>
  <div class="card"><h3><small>REGULAR CHECK</small>매장 점검</h3><p>익산·전북 거래처는 직접 방문해 추출 상태를 점검합니다.</p></div>
  <div class="card"><h3><small>TRAINING</small>추출 교육</h3><p>쿡커피 커피바에서, 또는 매장에 찾아가 직원 추출 교육을 진행합니다.</p></div>
  <div class="card"><h3><small>FAMILY</small>패밀리 가격</h3><p>쿡커피 패밀리(납품 거래처)가 되면 이달의 커피를 더 저렴한 가격에 받으실 수 있습니다. 블랜드 메뉴에 싱글오리진 메뉴까지 부담 없이 더할 수 있습니다.</p></div>
  <div class="card"><h3><small>APP</small>전용 앱 주문</h3><p>거래처 전용 주문 앱에서 주문하고 결제까지 한 번에 끝납니다. 배송 현황도 앱에서 바로 확인할 수 있습니다.</p></div>
</div>"""

STEPS = """
<ol class="steps">
  <li><b>납품 문의서 작성</b><p>매장 정보, 쓰는 장비, 월 사용량을 남겨주세요.</p></li>
  <li><b>원두 추천과 상담</b><p>문의서를 보고 매장에 맞는 원두를 추천드립니다. 전북 밖은 화상으로 상담합니다.</p></li>
  <li><b>샘플 테스트</b><p>익산·전주·군산은 샘플을 들고 찾아갑니다. 그 밖의 지역은 택배로 보내드립니다. 커피바에 오셔서 맛보셔도 됩니다.</p></li>
  <li><b>정기 납품</b><p>전용 앱으로 주문하면 볶아서 보내드립니다.</p></li>
</ol>"""

TERMS = f"""
<table class="terms">
  <tr><th>주문</th><td>거래처 전용 앱에서 주문·결제·배송 확인</td></tr>
  <tr><th>로스팅</th><td>주문을 받으면 볶고, 컵으로 확인한 뒤 보냅니다</td></tr>
  <tr><th>배송</th><td>택배 발송, 4kg 이상 무료배송</td></tr>
  <tr><th>세금계산서</th><td>매월 말 일괄 발행</td></tr>
  <tr><th>샘플</th><td>익산·전주·군산은 방문, 그 밖은 화상 상담 후 택배</td></tr>
  <tr><th>최소 주문</th><td>{ph('최소 주문량')}</td></tr>
  <tr><th>단가</th><td>원두 종류와 월 사용량에 맞춰 안내</td></tr>
</table>"""

BEANS = [
    ("앤서 블렌드", "미디엄 다크", "answer"),
    ("타입B 블렌드", "미디엄", "typeb"),
    ("베리라이크 블랜드", "미디엄 라이트", "berrylike"),
    ("디카페인 블렌드 잘잠", "디카페인", "jaljam"),
]

def bean_cards(detail=False):
    out = []
    for name, roast, key in BEANS:
        extra = ""
        if detail:
            extra = f'<p class="meta">컵노트 {ph("대표 3개")}</p><p class="links"><a href="{FORM}">이 원두 납품 문의</a> · <a href="{st("beans-" + key)}">스마트스토어</a></p>'
        out.append(f'<div class="card bean"><h3><small>{roast}</small>{name}</h3><p>{ph("이런 매장·메뉴에 맞다 한 줄")}</p>{extra}</div>')
    mc = f'<div class="card bean"><h3><small>매달 바뀌는 싱글오리진</small>이달의 커피</h3><p>쿡커피 패밀리는 패밀리 가격으로 받아 싱글오리진 메뉴로 팔 수 있습니다. 11월은 온두라스 엘 테레로 티피카 워시드입니다.</p>'
    if detail:
        mc += f'<p class="links"><a href="{FORM}">납품 문의</a> · <a href="{st("beans-monthly", SUB)}">정기구독</a></p>'
    mc += '</div>'
    out.append(mc)
    return '<div class="grid g5">' + "".join(out) + '</div>'

ROASTERY = """
<ul class="list">
  <li><b>생산 로스터</b><span>Coffee Bob 15kg</span></li>
  <li><b>샘플 로스터</b><span>ROEST S100</span></li>
  <li><b>측정</b><span>색도계. 미디엄은 분쇄 원두 Agtron 70대 초반으로 맞춥니다</span></li>
  <li><b>그라인더</b><span>Mahlkönig E65 GBW, EK43</span></li>
</ul>"""

PROCESS = f"""
<ol class="process">
  <li><div class="shot">{ph('사진: 생두')}</div><b>생두</b><p>새 생두가 들어오면 샘플 로스터로 먼저 볶습니다.</p></li>
  <li><div class="shot">{ph('사진: ROEST')}</div><b>샘플 로스팅</b><p>ROEST S100으로 맛을 잡습니다.</p></li>
  <li><div class="shot">{ph('사진: 커피밥')}</div><b>생산 로스팅</b><p>Coffee Bob 15kg으로 옮겨 주문 받은 만큼 볶습니다.</p></li>
  <li><div class="shot">{ph('사진: 커핑')}</div><b>컵 확인 후 출고</b><p>떫음이나 쓴맛이 없는지 컵으로 확인하고 보냅니다.</p></li>
</ol>"""

FAQ = [
    ("소량으로도 납품받을 수 있나요?", "가능합니다. 월 사용량을 알려주시면 맞춰서 안내드립니다."),
    ("카페 오픈 전인데 상담받을 수 있나요?", "네. 원두 선택부터 메뉴 레시피까지 오픈 준비 단계에서 함께 잡아드립니다."),
    ("지금 쓰는 원두에서 바꾸면 손님이 눈치챌까요?", "지금 메뉴 맛을 먼저 맛보고, 손님이 익숙한 방향을 지키면서 바꾸는 방법을 같이 찾습니다."),
    ("전북 밖에서도 납품받을 수 있나요?", "네. 택배로 보내드립니다. 화상으로 먼저 상담하고, 샘플도 택배로 보내드립니다."),
    ("원두는 언제 볶나요?", "주문을 받으면 볶습니다. 원두 재고를 쌓아 두지 않고, 출고 전에 컵으로 확인한 뒤 보냅니다."),
    ("디카페인도 납품되나요?", "네. 디카페인 블렌드 잘잠을 납품합니다."),
    ("싱글오리진 메뉴도 하고 싶어요.", "쿡커피 패밀리는 매달 바뀌는 이달의 커피를 패밀리 가격으로 받을 수 있습니다."),
    ("세금계산서는 어떻게 받나요?", "매월 말 일괄 발행합니다."),
    ("최소 주문량이 있나요?", ph("최소 주문량 답")),
]

def faq_html(items):
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)

GUIDE_POSTS = [
    ("https://ilsang-04.tistory.com/6", "[가공 0] 가공은 벗기고 말리는 일이다"),
    ("https://ilsang-04.tistory.com/7", "[가공 1] 워시드는 모든 가공의 기준이다"),
    ("https://ilsang-04.tistory.com/8", "[가공 2] 깨끗한 내추럴은 하늘이 허락해야 한다"),
    ("https://ilsang-04.tistory.com/9", "[가공 3] 허니 프로세싱"),
    ("https://ilsang-04.tistory.com/10", "[가공 4] 애너로빅 프로세싱"),
    ("https://ilsang-04.tistory.com/12", "[가공 5] 효모 접종·코퍼먼트·인퓨즈드"),
]

def build():
    sm = []
    # ---------- 홈 ----------
    body = f"""
<div class="hero"><div class="in">
  <p class="eyebrow">익산 로스터리 · 카페 원두 납품 · KOOK COFFEE ROASTERS</p>
  <h1><span>커피가 맛있다고 손님이 더 오지 않습니다.</span><span>다만 커피가 맛이 없다면 오늘 온 손님은 다시 오지 않습니다.</span><span class="last">쿡커피는 단골을 만들 고리가 되어 드리겠습니다.</span></h1>
  <div class="btns">
    <a class="btn main" href="{FORM}">원두 납품 문의 <small>WHOLESALE</small></a>
    <a class="btn ghost" href="/coffeebar/">커피바에서 맛보기 <small>VISIT</small></a>
  </div>
  <p class="hero-shop"><a href="{st('hero')}">집에서 드실 원두는 스마트스토어에서 →</a></p>
</div></div>

<section><div class="in">
  <div class="facts">
    <div><b>15년</b><span>로스팅 경력</span></div>
    <div><b>20회</b><span>대회 수상</span></div>
    <div><b>결선 4위</b><span>2027 코리아 브루어스컵 (준결선 1위)</span></div>
    <div><b>주문 후</b><span>로스팅, 재고 없음</span></div>
  </div>
  <div class="quality">
    <blockquote>
      <p>커피는 매일 변합니다. 매장의 온도, 사무실의 습도, 그리고 머신의 컨디션.</p>
      <p>그때그때 불안함을 느끼시지 못할 수 있습니다.</p>
      <p>그러나 우리는 그 매일 달라지는 커피 맛을 안정되게 만들어 드립니다.</p>
      <p class="sign">안정적인 품질, 쿡커피입니다.</p>
    </blockquote>
    <img src="/img/pour.jpg" alt="필터커피를 잔에 따르는 모습" loading="lazy">
  </div>
</div></section>

<section class="alt"><div class="in">
  <p class="kicker">WHY KOOK · 쿡커피 납품이 다른 점</p>
  <h2>규모 대신 컵으로 약속합니다</h2>
  {DIFF}
</div></section>

<section><div class="in">
  <p class="kicker">COFFEE · 원두 고르기</p>
  <h2>우리 카페엔 어떤 원두가 맞을까요?</h2>
  {bean_cards()}
  <div class="more"><a class="btn line" href="/beans/">원두 자세히 보기</a></div>
</div></section>

<section class="alt"><div class="in">
  <p class="kicker">QUALITY · 품질 관리</p>
  <h2>볶고, 측정하고, 마셔 보고 보냅니다</h2>
  {PROCESS}
</div></section>

<section><div class="in">
  <p class="kicker">FAMILY · 쿡커피 패밀리 지원</p>
  <h2>원두를 보내는 데서 끝내지 않습니다</h2>
  {SUPPORT}
</div></section>

<section class="alt"><div class="in split">
  <div class="txt">
    <p class="kicker">TERMS · 납품 조건</p>
    <h2>거래 전에 궁금한 조건</h2>
    {TERMS}
  </div>
  <div class="txt">
    <p class="kicker">HOW · 시작하는 방법</p>
    <h2>문의에서 납품까지 4단계</h2>
    {STEPS.replace('class="steps"', 'class="steps v"')}
  </div>
</div></section>

<section><div class="in">
  <p class="kicker">FAMILY STORIES · 거래처 이야기</p>
  <h2>먼저 함께한 사장님들</h2>
  <div class="grid">
    <div class="card"><p>{ph('거래처 1 이름·지역·한 줄 (공개 동의 받은 곳)')}</p></div>
    <div class="card"><p>{ph('거래처 2')}</p></div>
    <div class="card"><p>{ph('거래처 3')}</p></div>
  </div>
</div></section>
"""
    sm.append(page("/", "쿡커피로스터즈 | 카페 원두 납품 · 익산 스페셜티 커피 로스터리",
                   "익산 스페셜티 커피 로스터리 쿡커피로스터즈의 카페 원두 납품. 15년 로스팅, 대회 수상 20회, 2027 코리아 브루어스컵 결선 4위. 떫거나 쓰면 보내지 않습니다.", body))

    # ---------- 소개 ----------
    body = f"""
<section class="page-head"><div class="in">
  <p class="kicker">ABOUT · 쿡커피 소개</p>
  <h1>원두를 볶는 정국원입니다</h1>
  <p class="lead">15년째 원두를 볶고 있습니다. 대회 수상 20회, 2027 코리아 브루어스컵 챔피언십 준결선 1위, 결선 4위. 익산에서 로스터리와 커피바를 운영합니다.</p>
</div></section>
<section><div class="in split">
  <div class="txt">
    <p class="kicker">STANDARD · 쿡커피의 기준</p>
    <h2>떫음과 쓴맛은 실패입니다</h2>
    <ul class="list">
      <li><b>깨끗한 컵</b><span>향미가 조금 덜 살아도, 떫거나 쓰지 않은 커피를 먼저 둡니다.</span></li>
      <li><b>주문 후 로스팅</b><span>주문을 받으면 볶습니다. 원두 재고를 쌓아 두지 않습니다.</span></li>
      <li><b>출고 전 확인</b><span>볶은 날 바로 보내지 않고, 컵으로 확인한 뒤 보냅니다.</span></li>
      <li><b>매일 마시는 커피</b><span>편하게 마시되, 어떻게 마셔도 품질을 잃지 않는 커피를 볶습니다.</span></li>
    </ul>
  </div>
  <div><img src="/img/kbrc.jpg" alt="2027 코리아 브루어스컵 결선 무대의 정국원" loading="lazy"><p class="credit">2027 코리아 브루어스컵 결선. 사진 Korea Coffee Championships</p></div>
</div></section>
<section class="alt"><div class="in split rev">
  <div class="txt">
    <p class="kicker">ROASTERY · 로스팅실</p>
    <h2>설비</h2>
    {ROASTERY}
  </div>
  <img src="/img/cup.jpg" alt="쿡커피로스터즈 컵과 아이스 커피" loading="lazy">
</div></section>
<section><div class="in">
  <p class="kicker">TEACHER · 커피 선생님</p>
  <h2>인스타그램과 블로그에서 커피를 가르칩니다</h2>
  <p class="lead">가공, 로스팅, 추출을 한 편에 하나씩 정리합니다.</p>
  <div class="more"><a class="btn line" href="/guide/">사장님 가이드 보기</a><a class="btn line" href="https://www.instagram.com/kookwon_coffee/">@kookwon_coffee</a></div>
</div></section>
"""
    sm.append(page("/about/", "쿡커피 소개 | 쿡커피로스터즈", "로스터 정국원. 15년 로스팅, 대회 수상 20회, 2027 코리아 브루어스컵 결선 4위. 떫음과 쓴맛은 실패라는 기준으로 볶습니다.", body))

    # ---------- 원두 ----------
    body = f"""
<section class="page-head"><div class="in">
  <p class="kicker">COFFEE · 원두</p>
  <h1>블렌드, 디카페인, 이달의 커피</h1>
  <p class="lead">납품 원두의 92%가 블렌드입니다. 매장 기본 메뉴는 블렌드로, 싱글오리진 메뉴는 이달의 커피로 더할 수 있습니다.</p>
</div></section>
<section><div class="in">
  {bean_cards(detail=True)}
  <div class="more"><a class="btn main" href="{st('beans-all')}">스마트스토어에서 전체 원두 보기 <small>SHOP</small></a></div>
</div></section>
"""
    sm.append(page("/beans/", "원두 라인업 | 쿡커피로스터즈", "쿡커피로스터즈 납품 원두. 앤서 블렌드, 타입B 블렌드, 베리라이크 블랜드, 디카페인 블렌드 잘잠, 이달의 커피.", body))

    # ---------- 납품 안내 ----------
    body = f"""
<section class="page-head"><div class="in">
  <p class="kicker">WHOLESALE · 납품 안내</p>
  <h1>카페 원두는 매번 같은 맛이어야 합니다</h1>
  <p class="lead">좋은 커피 한 잔에는 원두만 필요한 게 아닙니다. 레시피, 장비, 물, 그리고 맛이 흔들릴 때 같이 원인을 찾아줄 사람이 필요합니다. 쿡커피로스터즈는 원두를 보내는 데서 끝내지 않고, 사장님 매장에서 그 맛이 나올 때까지 함께합니다.</p>
</div></section>
<section><div class="in"><p class="kicker">WHY KOOK</p><h2>쿡커피 납품이 다른 점</h2>{DIFF}</div></section>
<section class="alt"><div class="in"><p class="kicker">FAMILY</p><h2>쿡커피 패밀리 지원</h2>{SUPPORT}</div></section>
<section><div class="in"><p class="kicker">HOW</p><h2>시작하는 방법</h2>{STEPS}</div></section>
<section class="alt"><div class="in"><p class="kicker">TERMS</p><h2>납품 조건</h2>{TERMS}</div></section>
<section><div class="in"><p class="kicker">FAQ</p><h2>자주 묻는 질문</h2>{faq_html(FAQ[:5])}<div class="more"><a class="btn line" href="/faq/">질문 전체 보기</a></div></div></section>
"""
    sm.append(page("/wholesale/", "카페 원두 납품 안내 | 쿡커피로스터즈", "쿡커피로스터즈 카페 원두 납품 안내. 패밀리 지원, 시작하는 방법, 납품 조건. 익산·전주·군산은 샘플을 들고 찾아갑니다.", body))

    # ---------- 커피바 ----------
    body = f"""
<section class="page-head"><div class="in">
  <p class="kicker">COFFEE BAR · 커피바</p>
  <h1>쿡커피 원두를 바로 맛보는 곳</h1>
  <p class="lead">매달 바뀌는 이달의 커피를 필터커피와 밀크커피로 냅니다. 납품 상담 전에 원두를 맛보러 오셔도 됩니다.</p>
</div></section>
<section><div class="in split">
  <div class="txt">
    <ul class="list">
      <li><b>주소</b><span>전북특별자치도 익산시 군익로11길 5 1층</span></li>
      <li><b>영업시간</b><span>월~금 09:00~17:00 · 토 10:00~16:00 · 일 휴무</span></li>
      <li><b>전화</b><span><a href="tel:{TEL.replace('-','')}">{TEL}</a></span></li>
    </ul>
    <div class="more"><a class="btn main" href="{MAP}">네이버 지도에서 보기 <small>MAP</small></a></div>
  </div>
  <img src="/img/store.jpg" alt="쿡커피로스터즈 커피바 외관" loading="lazy">
</div></section>
"""
    sm.append(page("/coffeebar/", "커피바 | 쿡커피로스터즈 익산", "익산 쿡커피로스터즈 커피바. 이달의 커피를 필터커피와 밀크커피로 냅니다. 전북특별자치도 익산시 군익로11길 5 1층.", body))

    # ---------- 가이드 ----------
    posts = "".join(f'<li><a href="{u}">{t}</a></li>' for u, t in GUIDE_POSTS)
    body = f"""
<section class="page-head"><div class="in">
  <p class="kicker">GUIDE · 사장님 가이드</p>
  <h1>원두를 고르고 내리는 데 필요한 것</h1>
  <p class="lead">카페를 하며 자주 묻는 것들을 한 편에 하나씩 정리합니다.</p>
</div></section>
<section><div class="in">
  <h2>납품 전에 읽어 보세요</h2>
  <ul class="list links">
    <li>{ph('준비 중: 카페 원두 납품업체 고르는 법')}</li>
    <li>{ph('준비 중: 원두를 바꿀 때 손님이 알아챌까')}</li>
    <li>{ph('준비 중: 장비별 시작 레시피')}</li>
  </ul>
  <h2 style="margin-top:56px">커피 가공 시리즈</h2>
  <p class="lead">생두가 어떻게 만들어지는지, 가공마다 맛이 어떻게 달라지는지 정리한 블로그 글입니다.</p>
  <ul class="list links">{posts}</ul>
</div></section>
"""
    sm.append(page("/guide/", "사장님 가이드 | 쿡커피로스터즈", "카페 사장님을 위한 원두 선택·추출·커피 가공 정리. 쿡커피로스터즈 정국원.", body))

    # ---------- FAQ ----------
    body = f"""
<section class="page-head"><div class="in"><p class="kicker">FAQ</p><h1>자주 묻는 질문</h1></div></section>
<section><div class="in">{faq_html(FAQ)}</div></section>
"""
    sm.append(page("/faq/", "자주 묻는 질문 | 쿡커피로스터즈", "쿡커피로스터즈 원두 납품 자주 묻는 질문. 소량 납품, 오픈 전 상담, 전북 밖 납품, 로스팅 시점, 디카페인, 세금계산서.", body))

    # ---------- /shop 짧은 주소 ----------
    dest = STORE + "?nt_source=kookcoffee.com&nt_medium=shortlink"
    os.makedirs(os.path.join(ROOT, "shop"), exist_ok=True)
    open(os.path.join(ROOT, "shop", "index.html"), "w").write(
        f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>쿡커피로스터즈 스마트스토어</title>'
        f'<meta http-equiv="refresh" content="0;url={dest}"><link rel="canonical" href="{STORE}">'
        f'<script>location.replace({json.dumps(dest)})</script></head><body><a href="{dest}">스마트스토어로 이동</a></body></html>')

    # ---------- sitemap ----------
    paths = ["/", "/about/", "/beans/", "/wholesale/", "/coffeebar/", "/guide/", "/faq/"]
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        "".join(f"  <url><loc>https://kookcoffee.com{p}</loc></url>\n" for p in paths) + "</urlset>\n")
    print("built", len(sm) + 1, "pages")

if __name__ == "__main__":
    build()

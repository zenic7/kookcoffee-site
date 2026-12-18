#!/usr/bin/env python3
"""kookcoffee.com 정적 사이트 생성기. python3 build.py 로 모든 페이지를 다시 만든다."""
import os, json

ROOT = os.path.dirname(os.path.abspath(__file__))
STORE = "https://smartstore.naver.com/kookcoffeeroasters"
SUB = STORE + "/products/13041219806"
FORM = "https://docs.google.com/forms/d/e/1FAIpQLSeX3ZkQ2BTnq90Vz88jP0hwBI0DKdtCiyBFRJp2_1UiJfOwhg/viewform"
TEL = "0507-1398-7719"
MAP = "https://m.place.naver.com/restaurant/1770056361/home"
DM = "https://ig.me/m/kookwon_coffee"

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
<meta name="naver-site-verification" content="18fba7a319c7fd13ee628a78392087c691b2a1dc">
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
  <nav class="menu">{nav}<a class="shop" href="{st('nav')}">원두 구매</a><a class="cta" href="#contact">납품 문의</a></nav>
</div></header>
{body}
<section class="contact" id="contact"><div class="in">
  <p class="kicker">CONTACT · 문의</p>
  <h2>원두 납품 문의</h2>
  <p class="lead">납품 문의서에 상호와 지역을 남겨 주세요. 정국원이 직접 연락드리고, 상담 뒤 매장으로 찾아가 맛을 보여드립니다. 커피바에 오셔서 맛보셔도 됩니다. 카페 오픈 전이어도 괜찮습니다.</p>
  <div class="btns">
    <a class="btn main" href="{FORM}">원두 납품 문의하기 <small>FORM</small></a>
    <a class="btn ghost" href="/coffeebar/">커피바에서 직접 맛보기 <small>VISIT</small></a>
    <a class="btn ghost" href="tel:{TEL.replace('-','')}">전화 {TEL}</a>
  </div>
</div></section>
<footer><div class="in">
  상호 쿡커피 로스터즈 · 대표 정국원 · 사업자등록번호 574-10-02624<br>
  전북특별자치도 익산시 군익로11길 5 1층 · 전화 {TEL}<br>
  <a href="{st('footer')}">스마트스토어</a> · <a href="https://www.youtube.com/@kookwon">유튜브</a> · <a href="https://www.instagram.com/kookwon_coffee/">인스타그램</a> · <a href="/privacy/">개인정보처리방침</a><br>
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
def ask(second="line"):
    """문의 버튼 두 개. 첫 번째 문은 간단 문의서(모음 시트로 쌓임), 두 번째는 커피바 시음."""
    return (f'<div class="btns"><a class="btn main" href="{FORM}">원두 납품 문의하기 <small>FORM</small></a>'
            f'<a class="btn {second}" href="/coffeebar/">커피바에서 직접 맛보기 <small>VISIT</small></a></div>')

FACTS = """
<div class="facts">
  <div><b>20곳</b><span>납품 거래처</span></div>
  <div><b>60% 이상</b><span>8년 넘게 매장을 유지하고 있는 거래처</span></div>
  <div><b>15년</b><span>로스팅 경력, 대회 수상 20회</span></div>
  <div><b>결선 4위</b><span>2027 코리아 브루어스컵</span></div>
</div>"""

DIFF = """
<div class="grid g4">
  <div class="card"><h3><small>COFFEE</small>하나의 커피를 고집하지 않습니다</h3><p>케냐도 브라질도 수확 시기가 있고 맛있는 시기가 있습니다. 우리는 그때에 가장 맛있는 커피를 골라 로스팅합니다.</p></div>
  <div class="card"><h3><small>VISIT</small>상담 후 찾아가서 맛을 보여드립니다</h3><p>문의 주시면 먼저 상담하고, 약속한 날 매장으로 찾아가 맛을 보여드립니다. 전북 밖 매장은 상담 때 방법을 안내드립니다.</p></div>
  <div class="card"><h3><small>DIRECT</small>볶는 사람이 직접 답합니다</h3><p>원두는 정국원이 직접 볶습니다. 문의도, 맛이 흔들린다는 연락도 직접 받고 원인을 같이 찾습니다.</p></div>
  <div class="card"><h3><small>DAILY</small>매일 파는 커피를 볶습니다</h3><p>납품 원두의 92%가 아메리카노와 라떼에 들어가는 블랜드입니다.</p></div>
</div>"""

SUPPORT = """
<div class="grid">
  <div class="card"><h3><small>RECIPE</small>레시피 가이드</h3><p>매장 장비에 맞춰 원두별 추출 레시피를 드립니다. 에스프레소, 필터, 라떼 메뉴까지 시작 값을 함께 잡습니다.</p></div>
  <div class="card"><h3><small>FEEDBACK</small>상시 피드백</h3><p>맛이 달라졌다 싶으면 바로 연락 주세요. 원두 문제인지, 그라인더·물·레시피 문제인지 같이 찾습니다.</p></div>
  <div class="card"><h3><small>REGULAR CHECK</small>매장 점검</h3><p>익산·전북 거래처는 직접 방문해 추출 상태를 점검합니다.</p></div>
  <div class="card"><h3><small>TRAINING</small>추출 교육</h3><p>쿡커피 커피바에서, 또는 매장에 찾아가 직원 추출 교육을 진행합니다.</p></div>
  <div class="card"><h3><small>FAMILY</small>패밀리 가격</h3><p>쿡커피 패밀리(납품 거래처)가 되면 이달의 커피를 패밀리 가격으로 받습니다. 블랜드 메뉴에 싱글오리진 메뉴를 더하기 좋습니다.</p></div>
  <div class="card"><h3><small>APP</small>전용 앱 주문</h3><p>거래처 전용 주문 앱에서 주문과 결제가 한 번에 끝납니다. 배송 현황도 앱에서 확인합니다.</p></div>
</div>"""

STEPS = """
<ol class="steps">
  <li><b>문의</b><p>납품 문의서로 상호와 지역을 알려 주세요.</p></li>
  <li><b>상담</b><p>정국원이 직접 연락드립니다. 매장 메뉴와 장비, 월 사용량을 듣고 맞는 원두를 추천드립니다.</p></li>
  <li><b>방문 시음</b><p>상담 후 매장으로 찾아가 맛을 보여드립니다. 전북 밖 매장은 상담 때 방법을 안내드립니다. 커피바에 오셔서 맛보셔도 됩니다.</p></li>
  <li><b>정기 납품</b><p>전용 앱으로 주문하면 볶아서 보내드립니다.</p></li>
</ol>"""

TERMS = """
<table class="terms">
  <tr><th>시음</th><td>상담 후 찾아가서 맛을 보여드립니다. 전북 밖 매장은 상담 때 안내</td></tr>
  <tr><th>주문</th><td>거래처 전용 앱에서 주문·결제·배송 확인</td></tr>
  <tr><th>로스팅</th><td>주문을 받으면 볶고, 컵으로 확인한 뒤 보냅니다</td></tr>
  <tr><th>배송</th><td>택배 발송, 4kg 이상 무료배송</td></tr>
  <tr><th>세금계산서</th><td>매월 말 일괄 발행</td></tr>
  <tr><th>단가</th><td>원두 종류와 월 사용량에 맞춰 안내</td></tr>
</table>"""

BEANS = [
    ("앤서 블랜드", "미디엄 다크", "매장 기본 메뉴용 블랜드"),
    ("타입B 블랜드", "미디엄", "매장 기본 메뉴용 블랜드"),
    ("베리라이크 블랜드", "미디엄 라이트", "매장 기본 메뉴용 블랜드"),
    ("디카페인 블랜드 잘잠", "디카페인", "디카페인 메뉴용 블랜드"),
]

def bean_cards(detail=False):
    out = []
    for name, roast, use in BEANS:
        extra = '<p class="links"><a href="#contact">이 원두 납품 문의</a></p>' if detail else ""
        out.append(f'<div class="card bean"><h3><small>{roast}</small>{name}</h3><p>{use}</p>{extra}</div>')
    mc = '<div class="card bean"><h3><small>매달 바뀌는 싱글오리진</small>이달의 커피</h3><p>쿡커피 패밀리는 패밀리 가격으로 받아 매장에서 싱글오리진 메뉴로 판매합니다.</p>'
    if detail:
        mc += f'<p class="links"><a href="#contact">납품 문의</a> · <a href="{st("beans-monthly", SUB)}">이달의 커피 보기</a></p>'
    mc += '</div>'
    out.append(mc)
    return '<div class="grid g5">' + "".join(out) + '</div>'

ROASTERY = """
<ul class="list">
  <li><b>생산 로스터</b><span>Coffee Bob 15kg</span></li>
  <li><b>샘플 로스터</b><span>ROEST S100</span></li>
  <li><b>측정</b><span>색도계</span></li>
  <li><b>그라인더</b><span>Mahlkönig E65 GBW, EK43</span></li>
</ul>"""

PROCESS = """
<ol class="process">
  <li><div class="shot"><img src="/img/green.jpg" alt="로스팅 전 생두" loading="lazy"></div><b>생두</b><p>케냐도 브라질도 수확 시기가 있고 맛있는 시기가 있습니다. 우리는 그때에 가장 맛있는 커피를 골라 로스팅합니다.</p></li>
  <li><div class="shot"><img src="/img/beans.jpg" alt="로스터에서 나와 식고 있는 원두" loading="lazy"></div><b>로스팅</b><p>주문 받은 만큼 볶습니다.</p></li>
  <li><div class="shot"><img src="/img/cupping.jpg" alt="커핑 테이블에 놓인 컵" loading="lazy"></div><b>컵 확인</b><p>볶은 원두는 컵으로 먼저 마셔 봅니다. 떫음이나 쓴맛이 나면 보내지 않습니다.</p></li>
  <li><div class="shot"><img src="/img/packing.jpg" alt="출고를 기다리는 원두 봉투" loading="lazy"></div><b>출고</b><p>확인한 원두를 포장해 택배로 보냅니다.</p></li>
</ol>"""

FAQ = [
    ("문의는 어떻게 하나요?", "납품 문의서를 남겨 주세요. 정국원이 직접 연락드립니다."),
    ("납품 전에 맛을 볼 수 있나요?", "네. 문의 주시면 먼저 상담하고, 매장으로 찾아가 맛을 보여드립니다. 익산 커피바에 오셔서 맛보셔도 됩니다."),
    ("소량으로도 납품받을 수 있나요?", "가능합니다. 월 사용량을 알려주시면 맞춰서 안내드립니다."),
    ("카페 오픈 전인데 상담받을 수 있나요?", "네. 원두 선택부터 메뉴 레시피까지 오픈 준비 단계에서 함께 잡아드립니다."),
    ("지금 쓰는 원두에서 바꾸면 손님이 눈치챌까요?", "지금 메뉴 맛을 먼저 맛보고, 손님이 익숙한 방향을 지키면서 바꾸는 방법을 같이 찾습니다."),
    ("전북 밖에서도 납품받을 수 있나요?", "네. 원두는 택배로 보내드립니다. 시음 방법은 상담 때 안내드립니다."),
    ("원두는 언제 볶나요?", "주문을 받으면 볶습니다. 원두 재고를 쌓아 두지 않고, 출고 전에 컵으로 확인한 뒤 보냅니다."),
    ("디카페인도 납품되나요?", "네. 디카페인 블랜드 잘잠을 납품합니다."),
    ("싱글오리진 메뉴도 하고 싶어요.", "쿡커피 패밀리는 매달 바뀌는 이달의 커피를 패밀리 가격으로 받습니다."),
    ("세금계산서는 어떻게 받나요?", "매월 말 일괄 발행합니다."),
]

def faq_html(items):
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)

PRIVACY = [
    ("1. 받는 정보", ["성함, 연락처, 상호명과 지역", "(선택) 저희를 알게 된 경로"]),
    ("2. 쓰는 곳", ["원두 납품 상담, 방문 시음 일정 잡기, 견적 안내. 이 밖의 용도로 쓰지 않습니다."]),
    ("3. 보관 기간", ["문의하신 날부터 1년. 거래를 시작하면 거래가 끝날 때까지 보관합니다.", "기간이 지나면 바로 지웁니다. 세금계산서처럼 법으로 보관 기간이 정해진 자료는 그 기간 동안 보관합니다."]),
    ("4. 다른 곳에 주는지", ["제3자에게 제공하지 않습니다."]),
    ("5. 문의를 받는 도구", ["문의 양식은 Google LLC의 구글 폼으로 받습니다.", "남기신 내용은 이 회사의 서버(국외)에 저장됩니다."]),
    ("6. 본인의 권리", ["언제든 내 정보를 보여 달라, 고쳐 달라, 지워 달라고 요청하실 수 있습니다. 아래 연락처로 알려 주시면 바로 처리합니다."]),
    ("7. 책임자", ["쿡커피로스터즈 대표 정국원", "전북특별자치도 익산시 군익로11길 5 1층", "전화 0507-1398-7719", "이메일 7zenic@gmail.com"]),
]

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
  <p class="eyebrow">익산 스페셜티 커피 로스터리 · 카페 원두 납품 · KOOK COFFEE ROASTERS</p>
  <h1><span>커피가 맛있다고 손님이 더 오지 않습니다.</span><span>다만 커피가 맛이 없다면 오늘 온 손님은 다시 오지 않습니다.</span><span class="last">쿡커피는 단골을 만들 고리가 되어 드리겠습니다.</span></h1>
  {ask("ghost")}
  <p class="hero-shop"><a href="/coffeebar/">커피바에서 먼저 맛보기 →</a> · <a href="{st('hero')}">집에서 드실 원두는 스마트스토어에서 →</a></p>
</div></div>

<section><div class="in">
  {FACTS}
  <div class="quality">
    <blockquote>
      <p>커피는 매일 변합니다. 매장의 온도, 사무실의 습도, 그리고 머신의 컨디션.</p>
      <p>그때그때 불안함을 느끼시지 못할 수 있습니다.</p>
      <p>그러나 우리는 그 매일 달라지는 커피 맛을 안정되게 만들어 드립니다.</p>
      <p class="sign">안정적인 품질, 쿡커피입니다.</p>
    </blockquote>
    <img src="/img/espresso.jpg" alt="포터필터에서 에스프레소가 컵으로 떨어지는 모습" loading="lazy">
  </div>
</div></section>

<section class="alt"><div class="in">
  <p class="kicker">STANDARD · 쿡커피의 기준</p>
  <h2>우리의 기준은 추출이 어렵지 않은 일관된 커피 퀄리티입니다</h2>
  {DIFF}
</div></section>

<section><div class="in">
  <p class="kicker">COFFEE · 납품 원두</p>
  <h2>블랜드, 디카페인, 이달의 커피</h2>
  <p class="lead">매장 기본 메뉴는 블랜드로, 싱글오리진 메뉴는 이달의 커피로 더합니다. 어떤 원두가 맞을지는 상담 때 매장 메뉴와 장비를 듣고 추천드립니다.</p>
  {bean_cards()}
  <div class="more"><a class="btn line" href="/beans/">원두 자세히 보기</a></div>
</div></section>

<section class="alt"><div class="in split">
  <div class="txt">
    <p class="kicker">HOW · 시작하는 방법</p>
    <h2>문의에서 납품까지 4단계</h2>
    {STEPS.replace('class="steps"', 'class="steps v"')}
  </div>
  <div class="txt">
    <p class="kicker">TERMS · 납품 조건</p>
    <h2>거래 전에 궁금한 조건</h2>
    {TERMS}
  </div>
</div></section>

<section><div class="in">
  <p class="kicker">FAMILY · 쿡커피 패밀리 지원</p>
  <h2>원두를 보내는 데서 끝내지 않습니다</h2>
  {SUPPORT}
</div></section>

<section class="alt"><div class="in">
  <p class="kicker">ROASTING · 볶아서 보내기까지</p>
  <h2>볶고, 마셔 보고 보냅니다</h2>
  {PROCESS}
</div></section>
"""
    sm.append(page("/", "쿡커피로스터즈 | 카페 원두 납품 · 익산 스페셜티 커피 로스터리",
                   "익산 스페셜티 커피 로스터리 쿡커피로스터즈의 카페 원두 납품. 기준은 추출이 어렵지 않은 일관된 커피 퀄리티. 상담 후 찾아가서 맛을 보여드립니다.", body))

    # ---------- 소개 ----------
    body = f"""
<section class="page-head"><div class="in">
  <p class="kicker">ABOUT · 쿡커피 소개</p>
  <h1>원두를 볶는 정국원입니다</h1>
  <p class="lead">쿡커피로스터즈는 익산의 스페셜티 커피 로스터리입니다. 15년째 원두를 볶고 있습니다. 대회 수상 20회, 2027 코리아 브루어스컵 챔피언십 결선 4위. 익산에서 로스터리와 커피바를 운영합니다.</p>
</div></section>
<section><div class="in split">
  <div class="txt">
    <p class="kicker">STANDARD · 쿡커피의 기준</p>
    <h2>떫음과 쓴맛은 실패입니다</h2>
    <ul class="list">
      <li><b>추출이 쉬운 커피</b><span>우리의 기준은 추출이 어렵지 않은 일관된 커피 퀄리티입니다.</span></li>
      <li><b>깨끗한 컵</b><span>향미가 조금 덜 살아도, 떫거나 쓰지 않은 커피를 먼저 둡니다.</span></li>
      <li><b>주문 후 로스팅</b><span>주문을 받으면 볶습니다. 원두 재고를 쌓아 두지 않습니다.</span></li>
      <li><b>출고 전 확인</b><span>볶은 날 바로 보내지 않고, 컵으로 확인한 뒤 보냅니다.</span></li>
    </ul>
  </div>
  <img class="tall" src="/img/kook.jpg" alt="로스터 앞에서 커피를 맛보는 정국원" loading="lazy">
</div></section>
<section class="alt"><div class="in split rev">
  <div class="txt">
    <p class="kicker">ROASTERY · 로스팅실</p>
    <h2>설비</h2>
    {ROASTERY}
  </div>
  <img class="top" src="/img/roastery.jpg" alt="쿡커피로스터즈 로스팅실의 생산 로스터" loading="lazy">
</div></section>
<section><div class="in">
  <p class="kicker">TEACHER · 커피 선생님</p>
  <h2>인스타그램과 블로그에서 커피를 가르칩니다</h2>
  <p class="lead">가공, 로스팅, 추출을 한 편에 하나씩 정리합니다.</p>
  <div class="more"><a class="btn line" href="/guide/">사장님 가이드 보기</a><a class="btn line" href="https://www.instagram.com/kookwon_coffee/">@kookwon_coffee</a></div>
</div></section>
"""
    sm.append(page("/about/", "쿡커피 소개 | 쿡커피로스터즈", "익산 스페셜티 커피 로스터리 쿡커피로스터즈. 로스터 정국원, 15년 로스팅, 대회 수상 20회, 2027 코리아 브루어스컵 결선 4위.", body))

    # ---------- 원두 ----------
    body = f"""
<section class="page-head"><div class="in">
  <p class="kicker">COFFEE · 원두</p>
  <h1>우리는 하나의 커피를 고집하지 않습니다</h1>
  <p class="lead">케냐도 브라질도 수확 시기가 있고 맛있는 시기가 있습니다. 우리는 그때에 가장 맛있는 커피를 골라 로스팅합니다.</p>
  <p class="lead">납품 원두의 92%가 블랜드입니다. 매장 기본 메뉴는 블랜드로, 싱글오리진 메뉴는 이달의 커피로 더합니다.</p>
</div></section>
<section><div class="in">
  <div class="pair"><img src="/img/latte.jpg" alt="에스프레소가 우유 위로 떨어지는 아이스 라떼" loading="lazy"><img src="/img/espresso_cup.jpg" alt="쿡커피로스터즈 컵에 받는 에스프레소" loading="lazy"></div>
  {bean_cards(detail=True)}
  <div class="more"><a class="btn main" href="{st('beans-all')}">스마트스토어에서 소량 구매 <small>SHOP</small></a></div>
</div></section>
"""
    sm.append(page("/beans/", "원두 라인업 | 쿡커피로스터즈", "쿡커피로스터즈 납품 원두. 앤서 블랜드, 타입B 블랜드, 베리라이크 블랜드, 디카페인 블랜드 잘잠, 이달의 커피.", body))

    # ---------- 납품 안내 ----------
    body = f"""
<section class="page-head"><div class="in">
  <p class="kicker">WHOLESALE · 납품 안내</p>
  <h1>카페 원두는 매번 같은 맛이어야 합니다</h1>
  <p class="lead">좋은 커피 한 잔에는 원두만 필요한 게 아닙니다. 레시피, 장비, 물, 그리고 맛이 흔들릴 때 같이 원인을 찾아줄 사람이 필요합니다. 쿡커피로스터즈는 원두를 보내는 데서 끝내지 않고, 사장님 매장에서 그 맛이 나올 때까지 함께합니다.</p>
  {ask()}
</div></section>
<section class="tight"><div class="in">{FACTS}</div></section>
<section class="alt"><div class="in"><p class="kicker">STANDARD</p><h2>우리의 기준은 추출이 어렵지 않은 일관된 커피 퀄리티입니다</h2>{DIFF}</div></section>
<section><div class="in"><p class="kicker">HOW</p><h2>시작하는 방법</h2>{STEPS}</div></section>
<section class="alt"><div class="in"><p class="kicker">TERMS</p><h2>납품 조건</h2>{TERMS}</div></section>
<section><div class="in"><p class="kicker">FAMILY</p><h2>쿡커피 패밀리 지원</h2>{SUPPORT}</div></section>
<section class="alt"><div class="in"><p class="kicker">FAQ</p><h2>자주 묻는 질문</h2>{faq_html(FAQ[:6])}<div class="more"><a class="btn line" href="/faq/">질문 전체 보기</a></div></div></section>
"""
    sm.append(page("/wholesale/", "카페 원두 납품 안내 | 쿡커피로스터즈", "쿡커피로스터즈 카페 원두 납품 안내. 시작하는 방법, 납품 조건, 패밀리 지원. 상담 후 찾아가서 맛을 보여드립니다.", body))

    # ---------- 커피바 ----------
    body = f"""
<section class="page-head"><div class="in">
  <p class="kicker">COFFEE BAR · 커피바</p>
  <h1>쿡커피 원두를 바로 맛보는 곳</h1>
  <p class="lead">매달 바뀌는 이달의 커피를 에스프레소, 아메리카노, 밀크커피, 필터커피로 냅니다. 납품 상담 전에 원두를 맛보러 오셔도 됩니다.</p>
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
    sm.append(page("/coffeebar/", "커피바 | 쿡커피로스터즈 익산", "익산 쿡커피로스터즈 커피바. 이달의 커피를 에스프레소, 아메리카노, 밀크커피, 필터커피로 냅니다. 전북특별자치도 익산시 군익로11길 5 1층.", body))

    # ---------- 가이드 ----------
    posts = "".join(f'<li><a href="{u}">{t}</a></li>' for u, t in GUIDE_POSTS)
    body = f"""
<section class="page-head"><div class="in">
  <p class="kicker">GUIDE · 사장님 가이드</p>
  <h1>커피를 한 편에 하나씩 정리합니다</h1>
  <p class="lead">생두가 어떻게 만들어지는지, 가공마다 맛이 어떻게 달라지는지 정리한 블로그 글입니다.</p>
</div></section>
<section><div class="in">
  <h2>커피 가공 시리즈</h2>
  <ul class="list links">{posts}</ul>
</div></section>
"""
    sm.append(page("/guide/", "사장님 가이드 | 쿡커피로스터즈", "카페 사장님을 위한 커피 가공 정리. 쿡커피로스터즈 정국원.", body))

    # ---------- FAQ ----------
    body = f"""
<section class="page-head"><div class="in"><p class="kicker">FAQ</p><h1>자주 묻는 질문</h1></div></section>
<section><div class="in">{faq_html(FAQ)}</div></section>
"""
    sm.append(page("/faq/", "자주 묻는 질문 | 쿡커피로스터즈", "쿡커피로스터즈 원두 납품 자주 묻는 질문. 문의 방법, 방문 시음, 소량 납품, 오픈 전 상담, 전북 밖 납품, 로스팅 시점, 디카페인, 세금계산서.", body))

    # ---------- 개인정보처리방침 ----------
    items = "".join(f"<h3>{h}</h3>" + "".join(f"<p>{x}</p>" for x in ps) for h, ps in PRIVACY)
    body = f"""
<section class="page-head"><div class="in">
  <p class="kicker">PRIVACY</p>
  <h1>개인정보처리방침</h1>
  <p class="lead">쿡커피로스터즈(이하 "쿡커피")는 원두 납품 문의를 주신 분의 개인정보를 아래와 같이 다룹니다.</p>
</div></section>
<section><div class="in policy">
  {items}
  <p class="date">시행일: 2026년 12월 18일</p>
</div></section>
"""
    sm.append(page("/privacy/", "개인정보처리방침 | 쿡커피로스터즈", "쿡커피로스터즈 개인정보처리방침. 원두 납품 문의로 받은 정보의 항목, 쓰는 곳, 보관 기간.", body))

    # ---------- /shop 짧은 주소 ----------
    dest = STORE + "?nt_source=kookcoffee.com&nt_medium=shortlink"
    os.makedirs(os.path.join(ROOT, "shop"), exist_ok=True)
    open(os.path.join(ROOT, "shop", "index.html"), "w").write(
        f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>쿡커피로스터즈 스마트스토어</title>'
        f'<meta http-equiv="refresh" content="0;url={dest}"><link rel="canonical" href="{STORE}">'
        f'<script>location.replace({json.dumps(dest)})</script></head><body><a href="{dest}">스마트스토어로 이동</a></body></html>')

    # ---------- sitemap ----------
    paths = ["/", "/about/", "/beans/", "/wholesale/", "/coffeebar/", "/guide/", "/faq/", "/privacy/"]
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        "".join(f"  <url><loc>https://kookcoffee.com{p}</loc></url>\n" for p in paths) + "</urlset>\n")
    print("built", len(sm) + 1, "pages")

if __name__ == "__main__":
    build()

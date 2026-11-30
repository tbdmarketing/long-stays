# -*- coding: utf-8 -*-
"""All page content, in Traditional Chinese (Cantonese voice) and English.
Facts come from the 福岡住 ep1 voiceover and the room-tour voiceover."""

UPDATED = "2026-11-30"
STAY = {"zh": "2025 年 2 月至 5 月", "en": "February to May 2025"}

def fig(src, cap, wide=False):
    return f'<figure{" class=wide" if wide else ""}><img src="/img/fukuoka/{src}" alt="{cap}" loading="lazy" width="720" height="960"><figcaption>{cap}</figcaption></figure>'

# ---------- shared facts (used in key-facts boxes) ----------
FACTS = {
  "zh": [("城市", "日本福岡"), ("住咗幾耐", "3 個月（2025 年 2–5 月）"), ("租屋網站", "さくらす Sakurasu（monthly-fukuoka.co.jp）"),
         ("一個人月租", "約 HK$7,460，水電全包"), ("兩個人月租", "¥163,300，每人約 HK$4,450"), ("單位大小", "全屋約 20㎡（≈215 呎），房 6 帖"),
         ("地區", "博多區吳服町，近中洲"), ("交通", "行 2 分鐘到巴士站同地鐵站"), ("擔保人", "需要日本人擔保人")],
  "en": [("City", "Fukuoka, Japan"), ("Length of stay", "3 months (Feb–May 2025)"), ("Booked through", "Sakurasu (monthly-fukuoka.co.jp)"),
         ("Monthly cost, 1 person", "≈ HK$7,460, bills included"), ("Monthly cost, 2 people", "¥163,300, ≈ HK$4,450 each"), ("Size", "≈ 20 m² (215 sq ft); room is 6 tatami"),
         ("Area", "Gofukumachi, Hakata ward, near Nakasu"), ("Transport", "2-min walk to bus stop and subway"), ("Guarantor", "Japanese guarantor required")],
}

COST_TABLE = {
  "zh": [("租金", "HK$4,900"), ("水電", "HK$1,440"), ("管理費", "HK$820"), ("續約費", "HK$300"), ("合共（一個人一個月）", "≈ HK$7,460")],
  "en": [("Rent", "HK$4,900"), ("Utilities", "HK$1,440"), ("Management fee", "HK$820"), ("Renewal fee", "HK$300"), ("Total (1 person, 1 month)", "≈ HK$7,460")],
}

# ---------- FAQ bank (re-used on topic pages and the FAQ page) ----------
FAQ = {
 "foreigner": {
  "zh": ("外國人可唔可以喺福岡租月租公寓？", "可以。我用 さくらす（Sakurasu，monthly-fukuoka.co.jp）呢個福岡月租公寓網站，佢哋自己持有好多住宅單位再放租，可以短租，亦肯租俾外國人。不過要有日本人做擔保人。"),
  "en": ("Can foreigners rent a monthly apartment in Fukuoka?", "Yes. I used Sakurasu (monthly-fukuoka.co.jp), a Fukuoka monthly-apartment site that owns residential units and rents them out. It allows short stays and accepts foreigners, but you need a Japanese guarantor.")},
 "guarantor": {
  "zh": ("租福岡月租公寓要唔要擔保人？", "要。我租嘅時候需要一位日本人做擔保人，最後靠朋友嘅朋友幫手先租到。建議落訂前先搵好擔保人。"),
  "en": ("Do you need a guarantor to rent a monthly apartment in Fukuoka?", "Yes. I needed a Japanese guarantor; a friend of a friend helped. Line one up before you book.")},
 "cost1": {
  "zh": ("喺福岡一個人住一個月要幾錢？", "我嘅單位一個人住一個月大約 HK$7,460，已包水電：租金 HK$4,900、水電 HK$1,440、管理費 HK$820、續約費 HK$300（2025 年價錢，港幣為約數）。"),
  "en": ("How much does it cost to live in a Fukuoka monthly apartment?", "My flat cost about HK$7,460 a month for one person, bills included: rent HK$4,900, utilities HK$1,440, management fee HK$820 and a renewal fee of HK$300 (2025 prices, HKD approximate).")},
 "cost2": {
  "zh": ("兩個人一齊住要幾錢？", "多一個人住要加 extra fee。兩個人一個月 ¥163,300，夾埋每人大約 HK$4,450。"),
  "en": ("How much is it for two people?", "A second occupant adds an extra fee. For two people it was ¥163,300 a month, about HK$4,450 each.")},
 "hotel": {
  "zh": ("長住福岡應該住酒店定月租公寓？", "我初頭諗過住酒店，但酒店太貴，租耐咗都冇乜長住優惠。住一個月以上，月租公寓抵好多，而且有廚房、洗衣機。"),
  "en": ("Hotel or monthly apartment for a long stay in Fukuoka?", "I first looked at hotels, but they were too expensive with no real long-stay discount. For a month or more, a monthly apartment is much better value and comes with a kitchen and washing machine.")},
 "size": {
  "zh": ("福岡月租公寓有幾大？", "我住嗰間全屋約 20㎡（約 215 呎），房間 6 帖。一個人住 OK 但偏細，兩個人住就真係冇位行。"),
  "en": ("How big is a Fukuoka monthly apartment?", "Mine was about 20 m² (215 sq ft) in total, with a 6-tatami room. Fine for one person if a bit small; for two there's really no room to walk.")},
 "amenities": {
  "zh": ("月租公寓有咩設備？", "我間屋有玄關、獨立洗手間、有浴缸嘅浴室、全身鏡連鞋櫃、洗衣機、廚房（雪櫃、微波爐、電飯煲）、單人床、枱、電視，同埋可以晾衫嘅露台。"),
  "en": ("What's included in the apartment?", "Mine had a genkan entryway, separate toilet, bathroom with a bathtub, full-length mirror with shoe cabinet, washing machine, kitchen (fridge, microwave, rice cooker), single bed, desk, TV and a small balcony for drying laundry.")},
 "area": {
  "zh": ("福岡長住住邊區好？", "我住吳服町，喺中洲附近，屬住宅區，好靜但好方便：行 2 分鐘到巴士站同地鐵站，行 15–20 分鐘到博多或天神，附近有超市、藥妝店同便利店。"),
  "en": ("Which area of Fukuoka is good for a long stay?", "I stayed in Gofukumachi near Nakasu. It's residential and quiet but convenient: a 2-minute walk to the bus stop and subway, 15–20 minutes on foot to Hakata or Tenjin, with a supermarket, drugstore and convenience stores nearby.")},
 "two": {
  "zh": ("兩個人住月租公寓夠唔夠位？", "我覺得一個人住啱啱好，兩個人住就好逼，基本上冇位行。大部分單位都係設計俾一至兩個人，兩個人住建議揀大啲嘅房型。"),
  "en": ("Is a monthly apartment big enough for two?", "It suits one person. With two it's very tight, with basically no space to walk. Most units are designed for one or two people, so couples should pick a larger layout.")},
}

# ---------- pages ----------
# slug: path under the language root ("" = home). 'faq' lists FAQ keys shown on the page.
PAGES = [
 {"slug": "", "type": "home", "img": "street.jpg",
  "zh": {"title": "長住日記｜喺唔同城市住一排嘅真實租屋經驗", "nav": "主頁",
         "desc": "唔係旅行，係真係住落去。真實分享喺唔同城市長住：點樣租月租公寓、每月幾錢、住邊區、間屋有咩。第一站：福岡三個月。",
         "h1": "喺唔同城市住一排", "lead": "唔係旅行，係真係住落去。每個城市我都會分享點樣租屋、幾錢、住邊區同埋生活係點。"},
  "en": {"title": "Long Stays | Real notes on living a few months in different cities", "nav": "Home",
         "desc": "Not a holiday, actually living there. Real notes on renting monthly apartments abroad: costs, areas and what you get. First city: three months in Fukuoka.",
         "h1": "Living a while in different cities", "lead": "Not a holiday, actually living there. For each city I share how I found a place, what it cost, where to stay and what daily life was like."}},
 {"slug": "fukuoka", "type": "hub", "img": "street.jpg", "faq": ["foreigner", "cost1", "area", "size"],
  "zh": {"title": "福岡長住攻略：月租公寓、每月開支、住邊區（3 個月實錄）", "nav": "福岡長住攻略", "short": "福岡",
         "desc": "喺福岡住咗三個月嘅完整攻略：外國人點樣租月租公寓、一個人每月約 HK$7,460 水電全包、吳服町住得點、room tour 同常見問題。",
         "h1": "福岡長住攻略：我喺福岡住咗三個月",
         "tldr": "我 2025 年 2–5 月喺福岡住咗三個月，透過 さくらす（Sakurasu）租咗吳服町一間約 20㎡ 嘅月租公寓，一個人每月大約 HK$7,460，水電全包；需要日本人擔保人。"},
  "en": {"title": "Fukuoka Long-Stay Guide: Monthly Apartments, Costs & Where to Live", "nav": "Fukuoka guide", "short": "Fukuoka",
         "desc": "A complete guide from three months living in Fukuoka: how foreigners rent a monthly apartment, real costs (≈ HK$7,460/month, bills included), the Gofukumachi area, a room tour and FAQs.",
         "h1": "Fukuoka long-stay guide: three months living in Fukuoka",
         "tldr": "From February to May 2025 I lived in Fukuoka for three months in a ~20 m² monthly apartment in Gofukumachi, booked through Sakurasu. It cost about HK$7,460 a month for one person, bills included, and required a Japanese guarantor."}},
 {"slug": "fukuoka/monthly-apartment", "type": "article", "img": "kitchen.jpg", "faq": ["foreigner", "guarantor", "hotel"],
  "zh": {"title": "外國人點樣喺福岡租月租公寓？擔保人、網站同步驟", "nav": "點樣租月租公寓",
         "desc": "外國人喺日本好難短租？分享我點樣透過 さくらす（monthly-fukuoka.co.jp）喺福岡租到月租公寓、點解唔住酒店、擔保人要點搵，同租屋步驟。",
         "h1": "外國人點樣喺福岡租月租公寓？",
         "tldr": "日本好多業主唔租俾外國人，短租更難。我最後用福岡月租公寓網站 さくらす（Sakurasu）租到，佢哋可以短租、肯租俾外國人，但要有日本人做擔保人。"},
  "en": {"title": "How Foreigners Can Rent a Monthly Apartment in Fukuoka (Guarantor, Sites, Steps)", "nav": "Renting a monthly apartment",
         "desc": "Short-term rentals are hard for foreigners in Japan. Here's how I rented a monthly apartment in Fukuoka through Sakurasu (monthly-fukuoka.co.jp), why not a hotel, the guarantor requirement and step-by-step tips.",
         "h1": "How foreigners can rent a monthly apartment in Fukuoka",
         "tldr": "Many Japanese landlords won't rent to foreigners, and short stays are even harder. I rented through Sakurasu, a Fukuoka monthly-apartment site that allows short stays and accepts foreigners, but you need a Japanese guarantor."}},
 {"slug": "fukuoka/cost", "type": "article", "img": "room.jpg", "faq": ["cost1", "cost2", "hotel"],
  "zh": {"title": "福岡一個人住一個月幾錢？月租公寓真實開支（水電全包）", "nav": "每月開支",
         "desc": "福岡月租公寓一個人每月約 HK$7,460，水電全包：租金、水電、管理費、續約費逐項拆解；兩個人住 ¥163,300，每人約 HK$4,450。",
         "h1": "福岡一個人住一個月要幾錢？",
         "tldr": "我嘅福岡月租公寓一個人每月大約 HK$7,460，包租金、水電、管理費同續約費。兩個人住一個月 ¥163,300，每人約 HK$4,450。"},
  "en": {"title": "Cost of Living in a Fukuoka Monthly Apartment (Real Monthly Bill)", "nav": "Monthly costs",
         "desc": "What a Fukuoka monthly apartment really costs: about HK$7,460 a month for one person with bills included, line by line. For two people: ¥163,300, about HK$4,450 each.",
         "h1": "How much does a month in Fukuoka cost?",
         "tldr": "My Fukuoka monthly apartment cost about HK$7,460 a month for one person, covering rent, utilities, management fee and renewal fee. For two people it was ¥163,300 a month, about HK$4,450 each."}},
 {"slug": "fukuoka/room-tour", "type": "article", "img": "room.jpg", "faq": ["size", "amenities", "two"],
  "zh": {"title": "福岡月租公寓 Room Tour：20㎡ 有浴缸、廚房、洗衣機", "nav": "Room Tour",
         "desc": "睇吓福岡月租 HK$7,000 幾蚊嘅單位：玄關、有浴缸嘅浴室、廚房（雪櫃、微波爐、電飯煲）、洗衣機、6 帖房間同露台。全屋約 20㎡。",
         "h1": "福岡月租公寓 Room Tour：細，但樣樣齊",
         "tldr": "全屋約 20㎡（215 呎），房間 6 帖。有玄關、浴缸、洗衣機、廚房（雪櫃、微波爐、電飯煲）、單人床、枱、電視同晾衫露台。一個人住 OK，兩個人就好逼。"},
  "en": {"title": "Fukuoka Monthly Apartment Room Tour: 20 m² with Bathtub, Kitchen & Washer", "nav": "Room tour",
         "desc": "Inside a HK$7,000-ish/month Fukuoka monthly apartment: genkan, a bathroom with a bathtub, kitchen (fridge, microwave, rice cooker), washing machine, 6-tatami room and balcony. About 20 m².",
         "h1": "Fukuoka monthly apartment room tour: tiny but complete",
         "tldr": "About 20 m² (215 sq ft) with a 6-tatami room. It has a genkan, bathtub, washing machine, kitchen (fridge, microwave, rice cooker), single bed, desk, TV and a laundry balcony. Fine for one person, tight for two."}},
 {"slug": "fukuoka/gofukumachi", "type": "article", "img": "walk.jpg", "faq": ["area"],
  "zh": {"title": "福岡長住住邊區？吳服町實住評價：近中洲、博多、天神", "nav": "住邊區：吳服町",
         "desc": "福岡長住推介吳服町：近中洲嘅住宅區，好靜又方便，行 2 分鐘到巴士站同地鐵站，行 15–20 分鐘到博多或天神，附近有超市、藥妝店。",
         "h1": "福岡長住住邊區？我住吳服町嘅真實感受",
         "tldr": "吳服町喺中洲附近，係住宅區，好靜但好方便：行 2 分鐘到巴士站同地鐵站，行 15–20 分鐘到博多或天神，附近有超市、藥妝店同幾間便利店。"},
  "en": {"title": "Where to Stay in Fukuoka Long-Term: Gofukumachi Review (Near Nakasu, Hakata, Tenjin)", "nav": "Where to stay: Gofukumachi",
         "desc": "Why Gofukumachi works for a long stay in Fukuoka: a quiet residential area near Nakasu, 2 minutes to the bus and subway, a 15–20 minute walk to Hakata or Tenjin, with supermarkets and drugstores nearby.",
         "h1": "Where to stay in Fukuoka long-term: living in Gofukumachi",
         "tldr": "Gofukumachi is a quiet residential area near Nakasu that's still very convenient: a 2-minute walk to the bus stop and subway, 15–20 minutes on foot to Hakata or Tenjin, and a supermarket, drugstore and convenience stores nearby."}},
 {"slug": "fukuoka/faq", "type": "faq", "img": "street.jpg", "faq": ["foreigner", "guarantor", "cost1", "cost2", "hotel", "size", "amenities", "two", "area"],
  "zh": {"title": "福岡長住常見問題：月租公寓、擔保人、費用、大小", "nav": "常見問題",
         "desc": "福岡長住 FAQ：外國人可唔可以租月租公寓、要唔要擔保人、一個月幾錢、兩個人住幾錢、單位有幾大、住邊區好。",
         "h1": "福岡長住常見問題", "tldr": "以下答案全部來自我 2025 年喺福岡住三個月嘅親身經驗。"},
  "en": {"title": "Fukuoka Long-Stay FAQ: Monthly Apartments, Guarantors, Costs, Size", "nav": "FAQ",
         "desc": "Fukuoka long-stay FAQ: can foreigners rent monthly apartments, do you need a guarantor, monthly cost for one or two people, apartment size and the best area.",
         "h1": "Fukuoka long-stay FAQ", "tldr": "Every answer here comes from my own three months living in Fukuoka in 2025."}},
 {"slug": "about", "type": "about", "img": "me.jpg",
  "zh": {"title": "關於長住日記", "nav": "關於",
         "desc": "長住日記係一個香港人嘅長住紀錄：去唔同城市住一排，分享真實租屋經驗同開支。所有內容都係親身經歷，唔係廣告。",
         "h1": "關於長住日記", "tldr": "我係香港人，鍾意去唔同城市住一排，用當地人嘅方式生活。呢度記錄我每一站嘅真實租屋經驗同開支。"},
  "en": {"title": "About Long Stays", "nav": "About",
         "desc": "Long Stays is a Hong Konger's record of living a few months in different cities, sharing real rental experiences and costs. Everything is first-hand and unsponsored.",
         "h1": "About Long Stays", "tldr": "I'm from Hong Kong and I like living in different cities for a few months at a time. This site records the real rental experience and costs at each stop."}},
]

# ---------- page bodies ----------
def body(slug, L):
    zh = L == "zh"
    if slug == "fukuoka/monthly-apartment":
        return (f"""
<h2>{'點解唔住酒店？' if zh else 'Why not a hotel?'}</h2>
<p>{'初頭諗過住酒店，但係酒店太貴，租耐咗都冇乜特別優惠。住一個月以上，月租公寓抵好多，又有廚房同洗衣機。' if zh else 'At first I considered hotels, but they were too expensive and offered no real long-stay discount. For a month or more, a monthly apartment is far better value and comes with a kitchen and washing machine.'}</p>
<h2>{'點解外國人喺日本難租屋？' if zh else 'Why is renting hard for foreigners in Japan?'}</h2>
<p>{'日本好多業主唔想租俾外國人，短租就更加難。一般租約通常要簽長約，所以短期住要搵專做月租嘅公司。' if zh else 'Many landlords in Japan won\'t rent to foreigners, and short stays are even harder. Standard leases are long-term, so for a few months you need a company that specialises in monthly rentals.'}</p>
<h2>{'我用咩網站：さくらす（Sakurasu）' if zh else 'The site I used: Sakurasu (さくらす)'}</h2>
<p>{'最後搵到 さくらす 呢個網站，專租福岡嘅月租公寓。佢買咗好多日本住宅單位再放租出去，可以短租，又肯租俾外國人。入面有好多選擇，大部分啱一至兩個人住，都係細細個嘅單位。' if zh else 'I found Sakurasu, a site dedicated to monthly apartments in Fukuoka. They own many residential units and rent them out directly, so short stays are fine and foreigners are welcome. There\'s plenty of choice, mostly compact units for one or two people.'}</p>
<p><a href="https://monthly-fukuoka.co.jp/" rel="noopener" target="_blank">monthly-fukuoka.co.jp ↗</a></p>
<div class="tip"><b>{'⚠️ 要留意：擔保人' if zh else '⚠️ Heads up: guarantor'}</b><p>{'要有日本人做擔保人。今次靠朋友嘅朋友幫手先租到，所以最好一開始就問定身邊有冇日本朋友可以幫手。' if zh else 'You need a Japanese guarantor. A friend of a friend helped us, so ask around early to see who could vouch for you.'}</p></div>
<h2>{'租屋步驟' if zh else 'Step by step'}</h2>
<ol class="steps">
<li>{'決定住幾耐同幾多人住（多一個人會加錢）' if zh else 'Decide how long you\'re staying and how many people (a second person costs extra)'}</li>
<li>{'喺月租公寓網站揀地區同房型，留意近地鐵站同超市' if zh else 'Pick an area and layout on the monthly-apartment site; look for places near the subway and a supermarket'}</li>
<li>{'搵好日本人擔保人' if zh else 'Line up a Japanese guarantor'}</li>
<li>{'睇清楚張單包唔包水電、管理費同續約費' if zh else 'Check the quote includes utilities, management fee and renewal fee'}</li>
<li>{'確認入住日期，準備搬入' if zh else 'Confirm dates and move in'}</li>
</ol>
{fig('kitchen.jpg', '月租公寓有自己廚房' if zh else 'Monthly apartments come with a kitchen')}
""")
    if slug == "fukuoka/cost":
        rows = "".join(f'<tr{" class=total" if i == 4 else ""}><td>{a}</td><td>{b}</td></tr>' for i, (a, b) in enumerate(COST_TABLE[L]))
        return (f"""
<h2>{'一個人住：每月開支拆解' if zh else 'One person: the monthly bill, line by line'}</h2>
<p>{'張單有租金、水電、管理費同雜項：' if zh else 'The bill covers rent, utilities, management fee and extras:'}</p>
<table class="cost"><thead><tr><th>{'項目' if zh else 'Item'}</th><th>{'每月（港幣）' if zh else 'Per month (HKD)'}</th></tr></thead><tbody>{rows}</tbody></table>
<h2>{'兩個人住幾錢？' if zh else 'What about two people?'}</h2>
<p>{'多一個人住要加 extra fee。兩個人一個月 <b>¥163,300</b>，夾埋每人只係大約 <b>HK$4,450</b>。' if zh else 'A second occupant adds an extra fee. For two people it was <b>¥163,300</b> a month, so about <b>HK$4,450 each</b>.'}</p>
<h2>{'同住酒店比較' if zh else 'Compared with a hotel'}</h2>
<p>{'酒店太貴，租耐咗都冇乜長住優惠；月租公寓價錢已經包水電，仲有廚房可以自己煮，食飯都慳返唔少。喺福岡長住，都可以好抵。' if zh else 'Hotels were too expensive with no real long-stay discount. The monthly apartment price already includes bills, and having a kitchen to cook in saves even more. A long stay in Fukuoka can be great value.'}</p>
<div class="grid g3">{fig('sunny.jpg', '附近超市' if zh else 'Local supermarket')}{fig('naan.jpg', '超市手撕薄餅 ¥149' if zh else 'Supermarket naan, ¥149')}{fig('cooking.jpg', '屋企自己煮' if zh else 'Cooking at home')}</div>
<p class="note">{'＊以上係 2025 年嘅價錢，港幣係約數，實際以網站報價為準。' if zh else '*2025 prices; HKD figures are approximate. Check the site for current quotes.'}</p>
""")
    if slug == "fukuoka/room-tour":
        steps = [
          ("genkan.jpg", ("玄關", "一入門口就係玄關。好中意日本呢個設計，放鞋好方便。"), ("Genkan (entryway)", "Right inside the door is the genkan. I love this Japanese design: so easy for shoes.")),
          ("bath.jpg", ("洗手間同浴室", "左手邊係洗手間，都幾窄。打開呢道門就係沖涼位。屋企雖然細，但係依然有浴缸，超中意呢個位！"), ("Toilet and bathroom", "The toilet is on the left, and it's quite narrow. The next door opens to the shower. The flat is small, but it still has a bathtub. My favourite spot!")),
          ("kitchen.jpg", ("全身鏡、鞋櫃、洗衣機同廚房", "出嚟有塊全身鏡，鏡後面係鞋櫃，儲物空間都幾大。洗衣機收埋喺度。廚房可以煮嘢食，微波爐、雪櫃都有齊，連電飯煲都有。"), ("Mirror, storage, washer and kitchen", "Next is a full-length mirror with a shoe cabinet behind it: plenty of storage. The washing machine is tucked away here. The kitchen is good for cooking, with a microwave, fridge and even a rice cooker.")),
          ("room.jpg", ("房間（6 帖）", "入到房一眼睇晒：一張單人床、一張枱仔、一部電視。窗外有個露台仔，可以晾衫，好方便。"), ("The room (6 tatami)", "You see the whole room at once: a single bed, a small desk and a TV. Outside the window is a small balcony for drying laundry. Very handy.")),
        ]
        s = "".join(f'<div class="step"><img src="/img/fukuoka/{im}" alt="{(z if zh else e)[0]}" loading="lazy"><div><h2>{(z if zh else e)[0]}</h2><p>{(z if zh else e)[1]}</p></div></div>' for im, z, e in steps)
        amen = (["玄關", "獨立洗手間", "浴缸", "全身鏡", "鞋櫃", "洗衣機", "雪櫃", "微波爐", "電飯煲", "單人床", "枱", "電視", "露台"] if zh else
                ["Genkan", "Separate toilet", "Bathtub", "Full-length mirror", "Shoe cabinet", "Washing machine", "Fridge", "Microwave", "Rice cooker", "Single bed", "Desk", "TV", "Balcony"])
        return (f"""
<h2>{'設備一覽' if zh else 'What\'s included'}</h2>
<ul class="chips">{''.join(f'<li>{a}</li>' for a in amen)}</ul>
{s}
<h2>{'平面圖同大小' if zh else 'Floor plan and size'}</h2>
<p>{'全屋約 20㎡（≈ 215 呎），房間係 6 帖（洋室 6.0 帖）。' if zh else 'The whole flat is about 20 m² (≈ 215 sq ft); the room is 6 tatami (a 6.0-jō Western-style room).'}</p>
{fig('plan.jpg', '平面圖（相片：monthly-fukuoka.co.jp）' if zh else 'Floor plan (image: monthly-fukuoka.co.jp)', wide=True)}
<h2>{'我嘅評價' if zh else 'My verdict'}</h2>
<p>{'一個人住 OK，不過偏細；兩個人住就真係冇位行。整體嚟講，間屋雖然好細，但係樣樣嘢都有齊，住喺度真係幾方便。' if zh else 'Fine for one person, if a bit small; for two there\'s really no room to walk. Overall it\'s tiny, but it has everything, and living here was really convenient.'}</p>
""")
    if slug == "fukuoka/gofukumachi":
        return (f"""
<h2>{'吳服町喺邊？' if zh else 'Where is Gofukumachi?'}</h2>
<p>{'吳服町喺福岡市博多區，中洲附近，介乎博多同天神之間。屬於住宅區，住落好舒服、好靜，但又好方便。' if zh else 'Gofukumachi is in Fukuoka\'s Hakata ward near Nakasu, between Hakata and Tenjin. It\'s a residential area: comfortable and quiet, but still convenient.'}</p>
<ul class="facts">
<li><b>2 {'分鐘' if zh else 'min'}</b><span>{'行去巴士站同地鐵站' if zh else 'walk to the bus stop and subway'}</span></li>
<li><b>15–20 {'分鐘' if zh else 'min'}</b><span>{'行路去博多或天神，天氣好可以直接行過去' if zh else 'walk to Hakata or Tenjin; easy on a nice day'}</span></li>
<li><b>🛒</b><span>{'附近有超市、藥妝店，仲有幾間便利店' if zh else 'supermarket, drugstore and several convenience stores nearby'}</span></li>
</ul>
<div class="grid g3">{fig('walk.jpg', '附近街道' if zh else 'Around the block')}{fig('station.jpg', '地鐵站' if zh else 'Subway station')}{fig('sunny.jpg', '超市同藥妝店' if zh else 'Supermarket and drugstore')}</div>
<h2>{'日常買嘢方便嗎？' if zh else 'Is daily shopping easy?'}</h2>
<p>{'日常用品同食物都買得到：超市有熟食、便當同新鮮食材，藥妝店買日用品，加埋幾間便利店，基本上唔使走遠。' if zh else 'Everything you need day to day is close: the supermarket has ready meals, bentos and fresh food, the drugstore covers household items, and there are several convenience stores too.'}</p>
<div class="grid g3">{fig('soap.jpg', '洗潔精' if zh else 'Dish soap')}{fig('naan.jpg', '超市手撕薄餅 ¥149' if zh else 'Supermarket naan, ¥149')}{fig('katsu.jpg', '吉列豬扒便當' if zh else 'Katsu bento')}</div>
""")
    if slug == "about":
        return (f"""
<div class="verdict"><img src="/img/fukuoka/me.jpg" alt="" loading="lazy"><div>
<p>{'我唔係去旅行，係真係去住一排：租屋、買餸、自己煮飯，用當地人嘅方式生活。第一站係福岡，住咗三個月。' if zh else 'These aren\'t holidays. I actually live there for a while: renting a flat, grocery shopping and cooking, living like a local. The first stop was Fukuoka, for three months.'}</p>
<p>{'網站所有價錢、相片同評價都係親身經驗，並非廣告。價錢會變，落訂前請以官方報價為準。' if zh else 'All prices, photos and opinions here are first-hand and unsponsored. Prices change, so always check the official quote before booking.'}</p>
<p>{'我亦會喺社交平台出 Cantonese 片，記錄每個城市嘅生活。' if zh else 'I also make Cantonese videos about life in each city on social media.'}</p>
</div></div>
""")
    return ""

<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Regina's Travel · Free Style, Slow Travel</title>
  <style>
    :root { --bg: #F9F8F6; --ink: #1C1C1A; --muted: #666560; --green: #2B4C3F; --line: #E5E2DC; --card: #FFFFFF; }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body { background: var(--bg); color: var(--ink); font-family: -apple-system, "Noto Sans TC", sans-serif; line-height: 1.75; }
    .serif { font-family: "Noto Serif TC", Georgia, serif; }
    .wrap { max-width: 1120px; margin: 0 auto; padding: 0 28px; }
    header { display: flex; justify-content: space-between; align-items: center; padding: 24px 28px; max-width: 1120px; margin: 0 auto; border-bottom: 1px solid var(--line); }
    .brand-tag { font-size: 0.78rem; letter-spacing: 0.14em; color: var(--green); font-weight: 600; text-transform: uppercase; }
    .regina-logo { display: inline-flex; align-items: center; gap: 10px; padding: 8px 16px; border: 1.5px solid var(--green); color: var(--green); text-decoration: none; border-radius: 999px; transition: all 0.2s; }
    .regina-logo:hover { background: var(--green); color: #FFF; }
    .logo-monogram { width: 26px; height: 26px; border-radius: 50%; background: var(--green); color: #FFF; font-family: Georgia, serif; font-size: 0.75rem; display: flex; align-items: center; justify-content: center; font-weight: 700; }
    .regina-logo:hover .logo-monogram { background: #FFF; color: var(--green); }
    .hero { padding: 64px 0 48px; }
    .hero h1 { font-size: clamp(2rem, 4vw, 3rem); margin: 12px 0 16px; line-height: 1.25; }
    .hero p { color: var(--muted); max-width: 640px; font-size: 1.05rem; }
    .pills { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 24px; }
    .pill { background: #EFECE6; padding: 6px 14px; font-size: 0.84rem; color: var(--ink); }
    .sec { padding: 48px 0; border-top: 1px solid var(--line); }
    .grid-2 { display: grid; grid-template-columns: repeat(2, 1fr); gap: 24px; margin-top: 24px; }
    .card { background: var(--card); border: 1px solid var(--line); padding: 28px; }
    .card h3 { margin-bottom: 8px; font-size: 1.2rem; }
    .card p { color: var(--muted); font-size: 0.94rem; }
    .tabs { display: flex; flex-wrap: wrap; gap: 10px; margin: 20px 0 28px; }
    .tab-btn { background: var(--card); border: 1px solid var(--line); padding: 8px 16px; cursor: pointer; font-size: 0.9rem; }
    .tab-btn.active { background: var(--green); color: #FFF; border-color: var(--green); }
    .day-item { background: var(--card); border: 1px solid var(--line); padding: 20px 24px; margin-bottom: 14px; }
    .day-item strong { color: var(--green); display: block; font-size: 0.85rem; letter-spacing: 0.06em; }
    .budget-box { background: var(--green); color: #FFF; padding: 36px; margin-top: 24px; }
    .budget-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 24px; margin-top: 20px; }
    .b-card { background: rgba(255,255,255,0.1); padding: 20px; }
    footer { border-top: 1px solid var(--line); padding: 32px 0 56px; color: var(--muted); font-size: 0.88rem; display: flex; justify-content: space-between; }
    @media (max-width: 760px) { .grid-2, .budget-grid, header, footer { grid-template-columns: 1fr; flex-direction: column; align-items: flex-start; gap: 16px; } }
  </style>
</head>
<body>
  <header>
    <div>
      <div class="brand-tag">Regina's Travel · Free Style, Slow Travel</div>
      <div class="serif" style="font-weight:700; font-size:1.1rem;">影像與世界的足跡 · 私人遠行企劃</div>
    </div>
    <a href="#contact" class="regina-logo">
      <span class="logo-monogram">RH</span>
      <span style="font-size:0.85rem; font-weight:600; letter-spacing:0.06em;">REGINA HO</span>
    </a>
  </header>

  <main class="wrap">
    <section class="hero">
      <span class="brand-tag">NOVEMBER 2027 · SLOW JOURNEY</span>
      <h1 class="serif">向南，走進太平洋深處：<br />巴拿馬、加拉巴哥與復活節島慢遊</h1>
      <p>少一點趕路，多一點凝視。從巴拿馬運河老城出發，飛往赤道山城基多與加拉巴哥群島跳島，再南下智利探索聖地牙哥與復活節島。</p>
      <div class="pills">
        <span class="pill">2027 年 11 月上旬出發</span>
        <span class="pill">約 27–29 天彈性節奏</span>
        <span class="pill">16 人精品遊艇跳島</span>
        <span class="pill">零長途健行 · 定點連住</span>
      </div>
    </section>

    <section class="sec">
      <span class="brand-tag">HIGHLIGHTS</span>
      <h2 class="serif" style="margin-top:6px;">四大旅程亮點</h2>
      <div class="grid-2">
        <div class="card"><h3 class="serif">巴拿馬運河與老城慢活</h3><p>漫步世界遺產 Casco Viejo 殖民石板路、觀賞巨輪過船閘，走訪兩洋運河與生物多樣性博物館。</p></div>
        <div class="card"><h3 class="serif">加拉巴哥生態方舟</h3><p>連住阿約拉港同一間飯店，搭乘 16 人精品遊艇造訪三座無人島，與海獅、藍腳鰹鳥及野生象龜近距離相遇。</p></div>
        <div class="card"><h3 class="serif">復活節島千年謎團</h3><p>預留 4–5 天彈性慢遊，涵蓋全島摩艾採石場、鳥人村與 Ahu Tongariki 15 尊石像日出奇景。</p></div>
        <div class="card"><h3 class="serif">智利雙城文化散步</h3><p>走訪聖地牙哥前哥倫布藝術博物館、瓦爾帕萊索彩繪山城百年纜車與安第斯高山湖泊。</p></div>
      </div>
    </section>

    <section class="sec" id="itinerary">
      <span class="brand-tag">ITINERARY</span>
      <h2 class="serif" style="margin-top:6px;">三階段彈性路線總覽</h2>
      <div class="tabs">
        <button class="tab-btn active" onclick="filterDays('all', this)">全部階段</button>
        <button class="tab-btn" onclick="filterDays('p1', this)">Part 1｜巴拿馬 (Days 1–5)</button>
        <button class="tab-btn" onclick="filterDays('p2', this)">Part 2｜基多與加拉巴哥 (Days 6–14)</button>
        <button class="tab-btn" onclick="filterDays('p3', this)">Part 3｜智利與復活節島 (Days 15–28)</button>
      </div>
      <div class="day-item" data-part="p1"><strong>DAYS 1–5｜PANAMA CITY（4 晚）</strong><h3 class="serif">巴拿馬老城徒步、運河船閘與生物多樣性博物館</h3><p>經洛杉磯轉機抵達巴拿馬城；參觀 Miraflores 船閘、兩洋運河博物館與 Biomuseo，第 5 天中午搭乘 Copa 航空大白天抵達基多。</p></div>
      <div class="day-item" data-part="p2"><strong>DAYS 6–7｜QUITO &amp; MINDO（2 晚）</strong><h3 class="serif">赤道紀念碑、基多高空纜車與明多雲霧森林</h3><p>上午晴朗時搭纜車俯瞰安第斯雪山、下午走訪赤道太陽博物館；隔日前往低海拔明多森林賞蜂鳥與瀑布。</p></div>
      <div class="day-item" data-part="p2"><strong>DAYS 8–14｜GALAPAGOS ISLANDS（6 天 5 夜套裝＋緩衝日）</strong><h3 class="serif">聖克魯斯島象龜保護區、三座無人島遊艇與 Tortuga Bay</h3><p>參加 Nature Galapagos 16 人小團（連住 5 晚免搬行李），出海浮潛與觀鳥，第 13 天飛回本土休息準備南下智利。</p></div>
      <div class="day-item" data-part="p3"><strong>DAYS 15–21｜SANTIAGO &amp; EASTER ISLAND（復活節島 4–5 天彈性）</strong><h3 class="serif">聖地牙哥博物館巡禮與復活節島摩艾日出</h3><p>大件行李寄放聖地牙哥飯店，輕裝飛往復活節島完成兩日全島深度導覽與日出體驗（保留 4 或 5 天彈性空間）。</p></div>
      <div class="day-item" data-part="p3"><strong>DAYS 22–28｜VALPARAÍSO &amp; RETURN</strong><h3 class="serif">瓦爾帕萊索彩繪山城、邁波峽谷一日遊與平安返程</h3><p>漫步海港山城與聶魯達海邊故居，採買伴手禮後經洛杉磯返回台北。</p></div>
    </section>

    <section class="sec">
      <span class="brand-tag">BUDGET &amp; NOTES</span>
      <h2 class="serif" style="margin-top:6px;">透明預算評估（單人獨旅 vs 雙人同行）</h2>
      <div class="budget-box">
        <p style="opacity:0.9;">以下為約 28 天全程預估（含跨國與南美 3 段機票、加拉巴哥 6 日套裝、住宿餐飲與門票）：</p>
        <div class="budget-grid">
          <div class="b-card">
            <div style="font-size:0.82rem; opacity:0.8;">SOLO TRAVELER</div>
            <h3 class="serif" style="font-size:1.5rem; margin:6px 0;">約 NT$ 265,000 – 315,000</h3>
            <p style="font-size:0.88rem; opacity:0.9;">加拉巴哥單人套裝 $1,944 USD ＋ 全程單人房住宿評估。</p>
          </div>
          <div class="b-card">
            <div style="font-size:0.82rem; opacity:0.8;">2 TRAVELERS SHARING</div>
            <h3 class="serif" style="font-size:1.5rem; margin:6px 0;">約 NT$ 225,000 – 270,000／人</h3>
            <p style="font-size:0.88rem; opacity:0.9;">加拉巴哥雙人套裝 $1,767 USD／人 ＋ 雙人房分攤評估。</p>
          </div>
        </div>
        <p style="font-size:0.85rem; margin-top:18px; opacity:0.85;">※ 提醒：加拉巴哥國家公園門票（$200 USD）與過境卡（$20 USD）須備妥全新美金現鈔；復活節島公園門票為 $80 USD。</p>
      </div>
    </section>

    <footer id="contact">
      <div><strong class="serif" style="color:var(--ink);">Regina's Travel · Free Style, Slow Travel</strong> — 私人遠行檔案庫</div>
      <div>聯絡諮詢：<strong>Regina Ho</strong>（可透過主站社群與留言聯繫）</div>
    </footer>
  </main>

  <script>
    function filterDays(part, btn) {
      document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      document.querySelectorAll('.day-item').forEach(item => {
        item.style.display = (part === 'all' || item.dataset.part === part) ? 'block' : 'none';
      });
    }
  </script>
</body>
</html>

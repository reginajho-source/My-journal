<!-- 引入字體與 Tailwind CSS（若你的首頁 <head> 已經有引入，可省略這三行） -->
<script src="https://tailwindcss.com"></script>
<link href="https://googleapis.com" rel="stylesheet">

<section id="upcoming" class="bg-[#FAF8F5] text-[#1E293B] py-16 px-6 md:px-12 border-t border-slate-200" style="font-family: 'Noto Sans TC', sans-serif;">
  <div class="max-w-5xl mx-auto space-y-12">

    <!-- 區塊標題 Header -->
    <div class="border-b border-slate-300/80 pb-8">
      <div class="flex flex-wrap items-center gap-3 mb-3">
        <span class="text-xs font-bold tracking-widest uppercase text-[#C86D51]">03 / UPCOMING TRAVEL PLAN</span>
        <span class="text-xs px-3 py-0.5 rounded-full bg-[#0F2C3F] text-white">2027.11.10 出發 · 30 Days</span>
      </div>
      <h2 class="text-3xl md:text-4xl font-bold text-[#0F2C3F] leading-snug" style="font-family: 'Noto Serif TC', serif;">
        巴拿馬、基多、加拉巴哥與智利 30 日極致慢遊
      </h2>
      <p class="text-base md:text-lg text-slate-600 mt-2">
        30-Day Slow Travel Expedition: Panama Canal, Quito, Galapagos Islands & Chile (Santiago & Easter Island)
      </p>
      <p class="text-sm text-slate-500 mt-3">
        路線 Route：台北 TPE ➔ 舊金山/洛杉磯 ➔ 巴拿馬 PTY ➔ 基多 UIO ➔ 加拉巴哥 GPS ➔ 聖地牙哥 SCL ➔ 復活節島 IPC ➔ 洛杉磯 LAX ➔ 台北 TPE
      </p>
    </div>

    <!-- 預算估計表 Budget Estimation Table -->
    <div class="bg-white rounded-2xl shadow-sm border border-slate-200/90 p-6 md:p-8">
      <div class="flex flex-col md:flex-row md:items-end justify-between mb-6 pb-4 border-b border-slate-100">
        <div>
          <span class="text-xs font-bold tracking-wider uppercase text-[#C86D51]">ESTIMATED BUDGET</span>
          <h3 class="text-2xl font-bold text-[#0F2C3F] mt-1" style="font-family: 'Noto Serif TC', serif;">
            30 天行程預算估計表｜Estimated Trip Budget (USD)
          </h3>
        </div>
        <span class="text-xs text-slate-500 mt-2 md:mt-0">* 金額以美金 (USD) 計價，機票與住宿依實際預訂浮動</span>
      </div>

      <div class="overflow-x-auto">
        <table class="w-full text-left border-collapse text-sm">
          <thead>
            <tr class="bg-[#FAF8F5] text-[#0F2C3F] border-b-2 border-[#0F2C3F]/15">
              <th class="py-3.5 px-4 font-bold">階段與項目 / Phase & Item</th>
              <th class="py-3.5 px-4 font-bold">費用明細 / Cost Breakdown</th>
              <th class="py-3.5 px-4 font-bold text-right">預估金額 / Est. Cost</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-slate-100">
            <tr>
              <td class="py-4 px-4 font-semibold text-[#0F2C3F]">
                第一階段：巴拿馬 (Days 1–5)
                <div class="text-xs font-normal text-slate-500">Phase 1: Panama City & Canal</div>
              </td>
              <td class="py-4 px-4">
                運河 Miraflores 船閘與 IMAX 門票、兩洋運河博物館、Biomuseo、Uber 與餐飲（Guruwalk 導覽採自由小費制）
                <div class="text-xs text-slate-500 mt-0.5">Canal locks & IMAX, Canal Museum, Biomuseo, Uber & meals (Guruwalk tip-based)</div>
              </td>
              <td class="py-4 px-4 text-right font-semibold whitespace-nowrap">$200 – $300</td>
            </tr>
            <tr>
              <td class="py-4 px-4 font-semibold text-[#0F2C3F]">
                第二階段：基多一日遊 (Days 6–7)
                <div class="text-xs font-normal text-slate-500">Phase 2: Quito Guided Day Tours</div>
              </td>
              <td class="py-4 px-4">
                世界中心＋纜車＋舊城區一日遊 ($95) ＋ 明多雲霧森林賞蜂鳥一日遊 ($125)
                <div class="text-xs text-slate-500 mt-0.5">Middle of the World & Cable Car ($95) + Mindo Cloud Forest & Hummingbirds ($125)</div>
              </td>
              <td class="py-4 px-4 text-right font-semibold whitespace-nowrap">$220</td>
            </tr>
            <tr class="bg-[#C86D51]/5">
              <td class="py-4 px-4 font-semibold text-[#0F2C3F]">
                第二階段：加拉巴哥 6 天 5 夜 (Days 8–13)
                <div class="text-xs font-normal text-slate-500">Phase 2: Galapagos 6D5N Package</div>
              </td>
              <td class="py-4 px-4">
                Nature Galapagos 6D5N 套裝 ($1,767) ＋ 國家公園門票 ($200) ＋ 過境卡 ($20) ＋ 機場接駁 ($10+)
                <div class="text-xs text-slate-500 mt-0.5">6D5N Tour ($1,767) + National Park Fee ($200) + Transit Card ($20) + Bus ($10+)</div>
              </td>
              <td class="py-4 px-4 text-right font-bold text-[#C86D51] whitespace-nowrap">$1,997</td>
            </tr>
            <tr>
              <td class="py-4 px-4 font-semibold text-[#0F2C3F]">
                第三階段：智利與復活節島 (Days 15–27)
                <div class="text-xs font-normal text-slate-500">Phase 3: Santiago & Easter Island</div>
              </td>
              <td class="py-4 px-4">
                復活節島兩日全日遊＋Tongariki 日出、鳥人村半日遊、瓦爾帕萊索、邁波峽谷、黑島一日團與國家公園門票
                <div class="text-xs text-slate-500 mt-0.5">Rapa Nui 2-day & sunrise tour, Orongo half-day, Valparaíso, Cajón del Maipo, Isla Negra</div>
              </td>
              <td class="py-4 px-4 text-right font-semibold whitespace-nowrap">$750 – $950</td>
            </tr>
            <tr>
              <td class="py-4 px-4 font-semibold text-[#0F2C3F]">
                跨洲與南美內陸多段機票
                <div class="text-xs font-normal text-slate-500">International & Regional Flights</div>
              </td>
              <td class="py-4 px-4">
                台北-美國-巴拿馬 / 聖地牙哥-洛杉磯-台北聯程票 ＋ CM714 巴拿馬-基多、加拉巴哥、LATAM 聖地牙哥與復活節島航段
                <div class="text-xs text-slate-500 mt-0.5">TPE-US-PTY / SCL-LAX-TPE multi-city + PTY-UIO, Galapagos & LATAM flights</div>
              </td>
              <td class="py-4 px-4 text-right font-semibold whitespace-nowrap">$3,200 – $4,000</td>
            </tr>
            <tr>
              <td class="py-4 px-4 font-semibold text-[#0F2C3F]">
                其餘 24 晚住宿與日常餐飲
                <div class="text-xs font-normal text-slate-500">Hotels (24 Nights) & Daily Meals</div>
              </td>
              <td class="py-4 px-4">
                巴拿馬 (4晚)、基多 (4晚)、聖地牙哥 (9晚)、復活節島 (7晚) 住宿與三餐（已扣除加拉巴哥套裝含之 5 晚）
                <div class="text-xs text-slate-500 mt-0.5">Hotels in Panama, Quito, Santiago & Easter Island (excl. 5N Galapagos) + meals</div>
              </td>
              <td class="py-4 px-4 text-right font-semibold whitespace-nowrap">$2,400 – $3,200</td>
            </tr>
          </tbody>
          <tfoot>
            <tr class="bg-[#0F2C3F] text-white">
              <td colspan="2" class="py-4 px-4 font-bold">
                30 天總預算估計區間｜Total Estimated Budget (Per Person)
              </td>
              <td class="py-4 px-4 text-right font-bold text-lg text-amber-300 whitespace-nowrap">
                ~$8,767 – $10,667 USD
              </td>
            </tr>
          </tfoot>
        </table>
      </div>
    </div>

    <!-- 每日行程總表 Daily Itinerary -->
    <div class="space-y-6">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <span class="text-xs font-bold tracking-wider uppercase text-[#C86D51]">DAY-BY-DAY ITINERARY</span>
          <h3 class="text-2xl font-bold text-[#0F2C3F] mt-1" style="font-family: 'Noto Serif TC', serif;">
            30 天極致慢遊每日行程總表｜Bilingual Daily Schedule
          </h3>
        </div>
        <!-- 階段篩選按鈕 -->
        <div id="utp-tabs" class="flex flex-wrap gap-2"></div>
      </div>

      <!-- 行程卡片列表 -->
      <div id="utp-cards" class="space-y-6"></div>
    </div>

  </div>
</section>

<script>
const travelPhases = [
  {
    id: "p1",
    tabLabel: "Phase 1 · 巴拿馬 (Day 1–5)",
    titleZh: "第一階段：巴拿馬水陸運河與老城慢活（Day 1–5｜共 4 晚）",
    titleEn: "Phase 1: Panama Canal & Casco Viejo Slow Living (Days 1–5 | 4 Nights)",
    items: [
      {
        day: "Day 1–2",
        zhTitle: "台北（TPE）➔ 舊金山/洛杉磯 ➔ 巴拿馬城（PTY）",
        enTitle: "Taipei (TPE) ➔ SFO/LAX ➔ Panama City (PTY)",
        zhDesc: "搭乘跨洲多城市聯程票（經美國轉機 1 次）抵達巴拿馬城，入住飯店充分休息、調整時差。",
        enDesc: "Fly transpacific multi-city route via US transit (1 stop) to Panama City. Check in, rest, and recover from jet lag."
      },
      {
        day: "Day 3",
        zhTitle: "巴拿馬老城區（Casco Viejo）安頓與免費徒步導覽",
        enTitle: "Casco Viejo Stroll & Guruwalk Colonial Walking Tour",
        zhDesc: "搭 Uber 進老城區飯店辦理入住，下午在殖民風石板路街區喝杯巴拿馬藝伎咖啡、海濱步道散步，參加 Guruwalk 殖民老城免費徒步導覽。",
        enDesc: "Take Uber to Casco Viejo hotel. Enjoy Panamanian Geisha coffee on cobblestone streets, stroll the waterfront, and join the Guruwalk Colonial Tour.",
        url: "https://www.guruwalk.com/walks/64048-casco-experience-colonial-tour",
        urlText: "Guruwalk: Casco Experience Colonial Tour ↗"
      },
      {
        day: "Day 4",
        zhTitle: "巴拿馬運河（Miraflores 船閘）＋ 兩洋運河博物館",
        enTitle: "Panama Canal (Miraflores Locks) & Museo del Canal",
        zhDesc: "上午搭 Uber 前往 Miraflores 觀景台看巨型貨輪通過水閘門，並觀賞 IMAX 3D 運河歷史電影（建議先確認船隻動態）；下午回到老城區內的兩洋運河博物館（Museo del Canal）深入了解運河開鑿史。",
        enDesc: "Morning Uber to Miraflores Locks to watch giant cargo ships transit and watch the IMAX 3D film; afternoon visit to Museo del Canal in Casco Viejo."
      },
      {
        day: "Day 4B (彈性日)",
        zhTitle: "生物多樣性博物館（Biomuseo）＋ 阿馬多爾堤道（Amador Causeway）",
        enTitle: "Biomuseo & Amador Causeway Waterfront Walk",
        zhDesc: "上午參觀建築大師 Frank Gehry 設計的彩色幾何建築 Biomuseo（務必安排在上午前往，館方通常下午 3 點閉館，最後入館 14:00）；下午沿阿馬多爾堤道海濱步道散步，看排隊進運河的船隻與城市天際線。",
        enDesc: "Morning visit to Frank Gehry's Biomuseo (closes at 3 PM, last entry 2 PM); afternoon walk along Amador Causeway viewing ships queuing for the canal."
      },
      {
        day: "Day 5",
        zhTitle: "中午班機飛往厄瓜多基多（Copa CM 714）",
        enTitle: "Midday Flight to Quito, Ecuador (Copa Airlines CM 714)",
        zhDesc: "搭乘 Copa Airlines CM 714（12:06 起飛 ➔ 14:07 抵達基多），大白天安全進城。第一天動作放慢適應 2,850 公尺高海拔，晚餐喝熱湯早點休息。",

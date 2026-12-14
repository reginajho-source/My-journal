<section id="upcoming-travel-plan" style="font-family: sans-serif; max-width: 900px; margin: auto; padding: 20px;">
  <h2>2027 南美 30 天慢遊計畫 | 30-Day South America Slow Travel</h2>
  <p>巴拿馬 ➔ 厄瓜多（基多、加拉巴哥） ➔ 智利（聖地牙哥、復活節島）</p>

  <!-- 預算估計區塊 -->
  <div style="background: #f4f6f8; padding: 16px; border-radius: 8px; margin-bottom: 24px;">
    <h3>預估總預算 | Estimated Budget (USD)</h3>
    <ul>
      <li><strong>巴拿馬段 (Days 1–5)</strong>：交通與導覽約 $150–$250（含運河門票與市區移動）</li>
      <li><strong>基多一日遊與明多森林 (Days 6–7)</strong>：約 $220（$95 + $125 導覽團）</li>
      <li><strong>加拉巴哥六天五夜 (Days 8–13)</strong>：約 $1,997（團費 $1,767 + 國家公園 $200 + 過境卡 $20 + 接駁 $10）</li>
      <li><strong>智利與復活節島 (Days 15–27)</strong>：當地團費與交通約 $600–$900（不含跨洲機票與住宿）</li>
    </ul>
  </div>

  <!-- 階段行程卡片 (中英文並列) -->
  <div id="itinerary-cards"></div>
</section>

<script>
  const phases = [
    {
      stage: "第一階段：巴拿馬運河與老城 | Phase 1: Panama Canal & Old Town (Days 1–5)",
      days: [
        { d: "Day 1–3", zh: "抵達巴拿馬城、老城區漫步與免費導覽", en: "Arrive in Panama City, Casco Viejo walk & Guruwalk tour" },
        { d: "Day 4", zh: "Miraflores 船閘觀景與運河博物館、Biomuseo", en: "Miraflores Locks, Canal Museum & Biomuseo" },
        { d: "Day 5", zh: "搭乘 CM 714 飛往基多並適應高海拔", en: "Fly CM 714 to Quito & acclimatize to altitude" }
      ]
    },
    {
      stage: "第二階段：基多與加拉巴哥群島 | Phase 2: Quito & Galapagos (Days 6–14)",
      days: [
        { d: "Day 6–7", zh: "世界中心紀念碑、纜車、明多雲霧森林賞蜂鳥", en: "Mitad del Mundo, TelefériQo & Mindo Cloud Forest" },
        { d: "Day 8–13", zh: "加拉巴哥 6 天 5 夜跳島、象龜保護區與 Tortuga Bay", en: "Galapagos 6D5N island hopping, Giant Tortoises & Tortuga Bay" },
        { d: "Day 14", zh: "基多文創街區與藝術博物館緩衝日", en: "Quito La Floresta & Capilla del Hombre free day" }
      ]
    },
    {
      stage: "第三階段：智利聖地牙哥與復活節島 | Phase 3: Santiago & Easter Island (Days 15–27)",
      days: [
        { d: "Day 15–16", zh: "飛往聖地牙哥並轉機至復活節島看 Tahai 日落", en: "Fly to Santiago & Easter Island, Tahai sunset" },
        { d: "Day 17–23", zh: "摩艾石像全日遊、鳥人村與小鎮慢活後返聖地牙哥", en: "Moai full-day tours, Orongo & return to Santiago" },
        { d: "Day 24–27", zh: "瓦爾帕萊索、邁波峽谷、黑島故居與市區採買", en: "Valparaíso, Cajón del Maipo, Isla Negra & shopping" }
      ]
    },
    {
      stage: "第四階段：平安返程 | Phase 4: Return Flight (Days 28–30)",
      days: [
        { d: "Day 28–30", zh: "聖地牙哥經洛杉磯轉機返抵台北", en: "Santiago via LAX back to Taipei (TPE)" }
      ]
    }
  ];

  const container = document.getElementById("itinerary-cards");
  phases.forEach(p => {
    const block = document.createElement("div");
    block.style = "border: 1px solid #ddd; border-radius: 8px; padding: 16px; margin-bottom: 16px;";
    block.innerHTML = `<h4>${p.stage}</h4>` + p.days.map(item => 
      `<p><strong>${item.d}</strong>：${item.zh}<br><span style="color:#555; font-size:0.9em;">${item.en}</span></p>`
    ).join("");
    container.appendChild(block);
  });
</script>

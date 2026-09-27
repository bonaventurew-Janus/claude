---
type: source
source_type: article
kind: article
title: janus-competitor-charts
source_url: "https://fonts.googleapis.com\""
authors: []
captured_at: "2026-06-22T00:50:15Z"
sensitivity: dept
sensitivity_confidence: 0.6
topics: []
related: [competitor-charts-v3-scoring-evidence-internal, charts-v3-competitor-scoring-brief]
swept_from: janus-competitor-charts.html
swept_at: "2026-06-22T00:50:15Z"
slug: janus-competitor-charts-article
created: 2026-06-22
captured_by: bonaventure-wong
audience: department
updated: 2026-09-27
---
# janus-competitor-charts

<!DOCTYPE html>
<!--
  Janus HTML deck — Competitor charts (positioning matrix, capability matrix, landscape map)
  Entity: Janus Digital Singapore Pte. Ltd
  Companies: Honeywell, BrainBox AI, Siemens Simcenter, Altair, Azbil, 75F, PassiveLogic, Palantir
  Janus Digital HGTFT highlighted. Brand surface v1.0.
-->
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=1280, initial-scale=1">
<title>Competitor charts — Janus Digital</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,300;0,400;0,500;0,600;0,700;1,400;1,600&display=swap" rel="stylesheet">
<style>
  :root {
    --brand-orange: #FCB745;
    --brand-navy:   #013A7D;
    --brand-blue:   #028CDC;
    --brand-ink:    #000000;
    --brand-bg:     #FFFFFF;
    --ink-soft:     #5D676F;
    --hair:         #DBE4EA;

    --bg:           var(--brand-bg);
    --bg-dark:      var(--brand-navy);
    --bg-subtle:    #F7F9FA;
    --bg-orange-soft: #FEF5E0;
    --bg-navy-soft:   #DBEEFF;
    --ink:          var(--brand-ink);
    --ink-muted:    var(--ink-soft);
    --ink-faint:    #94A3B8;
    --ink-on-dark:  #FFFFFF;
    --ink-on-dark-muted: #B0B7BD;
    --border:       var(--hair);
    --border-strong: #C5D0D8;

    --font: 'Montserrat', Arial, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, sans-serif;
  }

  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    background: var(--bg);
    color: var(--ink);
    font-family: var(--font);
    font-size: 16px;
    line-height: 1.55;
    -webkit-font-smoothing: antialiased;
    overflow-x: hidden;
  }

  .deck { width: 100vw; }
  .slide {
    width: 100vw;
    min-height: 100vh;
    display: none;
    flex-direction: column;
    justify-content: flex-start;
    padding: 9vh 5vw 9vh;
    position: relative;
  }
  .slide.active { display: flex; }

  .header-band {
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 6px;
    background: var(--brand-orange);
    z-index: 2;
  }
  .logo-block {
    position: absolute;
    top: 3vh; right: 6vw;
    width: 116px; height: 40px;
    z-index: 3;
  }
  .logo-block svg { width: 100%; height: 100%; display: block; --fill-0: var(--brand-ink); }

  .eyebrow {
    font-weight: 700;
    font-size: 0.7rem;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: var(--brand-navy);
    margin-bottom: 0.6rem;
  }
  .title-lg {
    font-weight: 600;
    font-size: clamp(1.55rem, 2.9vw, 2.2rem);
    line-height: 1.15;
    letter-spacing: -0.015em;
    margin-bottom: 0.6rem;
  }
  .lede {
    font-weight: 400;
    font-size: clamp(0.92rem, 1.1vw, 1.02rem);
    color: var(--ink-muted);
    line-height: 1.55;
    max-width: 100ch;
    margin-bottom: 1.8vh;
  }

  .chart-wrap { width: 100%; align-self: flex-start; display: flex; justify-content: center; }
  .chart-wrap svg { width: auto; height: 57vh; max-width: 100%; display: block; }

  /* legend */
  .legend {
    display: flex;
    gap: 1.6rem;
    flex-wrap: wrap;
    margin-top: 0.6rem;
    font-size: 0.78rem;
    color: var(--ink-muted);
    align-items: center;
  }
  .legend .key { display: inline-flex; align-items: center; gap: 0.4rem; }
  .legend .dot { width: 12px; height: 12px; border-radius: 50%; display: inline-block; }

  /* capability matrix */
  .cap-table { width: 100%; border-collapse: collapse; margin-top: 0.6rem; font-size: 0.8rem; align-self: flex-start; }
  .cap-table th {
    background: var(--brand-navy);
    color: var(--ink-on-dark);
    padding: 0.5rem 0.3rem;
    font-weight: 700;
    font-size: 0.57rem;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    text-align: center;
    line-height: 1.25;
    vertical-align: bottom;
  }
  .cap-table th.firstcol { text-align: left; width: 17%; padding-left: 1rem; }
  .cap-table th:first-child { border-radius: 4px 0 0 0; }
  .cap-table th:last-child { border-radius: 0 4px 0 0; }
  .cap-table td {
    padding: 0.3rem 0.5rem;
    border-bottom: 1px solid var(--border);
    text-align: center;
    vertical-align: middle;
  }
  .cap-table td.name { text-align: left; padding-left: 1rem; font-weight: 600; color: var(--ink); }
  .cap-table td.name span { display: block; font-weight: 400; font-size: 0.72rem; color: var(--ink-muted); }
  .cap-table tr.janus td { background: var(--bg-navy-soft); }
  .cap-table tr.janus td.name { color: var(--brand-navy); }
  .cap-table tr.janus td:first-child { border-left: 3px solid var(--brand-navy); }
  .mark { font-size: 1.05rem; line-height: 1; }
  .m-full { color: var(--brand-navy); }
  .m-part { color: #8FA8C4; }
  .m-none { color: #CDD7E0; }
  .cap-legend { display: flex; gap: 1.4rem; margin-top: 0.7rem; font-size: 0.78rem; color: var(--ink-muted); flex-wrap: wrap; }

  /* landscape map */
  .map-grid {
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 1rem;
    align-self: flex-start;
    align-items: stretch;
    width: 100%;
    margin-top: 0.4rem;
  }
  .bucket {
    border: 1px solid var(--border);
    border-top: 3px solid var(--ink-soft);
    border-radius: 4px;
    padding: 1.1rem 1rem 1.2rem;
    display: flex;
    flex-direction: column;
  }
  .bucket .bk-title { font-weight: 700; font-size: 0.86rem; color: var(--ink); line-height: 1.25; margin-bottom: 0.2rem; min-height: 2.5em; }
  .bucket .bk-sub { font-size: 0.72rem; color: var(--ink-muted); margin-bottom: 0.8rem; line-height: 1.4; min-height: 3.8em; }
  .bucket .co {
    font-size: 0.84rem;
    color: var(--ink);
    padding: 0.4rem 0.6rem;
    background: var(--bg-subtle);
    border-radius: 3px;
    margin-bottom: 0.4rem;
    font-weight: 500;
  }
  .bucket.janus { background: var(--bg-navy-soft); border: 1px solid var(--brand-navy); border-top: 3px solid var(--brand-navy); }
  .bucket.janus .bk-title, .bucket.janus .bk-sub { color: var(--brand-navy); }
  .bucket.janus .co { background: #FFFFFF; color: var(--ink); }
  .bucket.janus .co.hero { background: var(--brand-navy); color: #FFFFFF; font-weight: 700; }

  .footer-note {
    position: absolute;
    bottom: 5.6vh;
    left: 5vw; right: 5vw;
    font-size: 0.84rem;
    color: var(--ink-muted);
    font-style: italic;
    text-align: center;
  }
  .copyright {
    position: absolute;
    bottom: 1.6rem;
    left: 6vw;
    font-size: 0.72rem;
    color: #8A9BAE;
    font-style: italic;
  }

  .nav {
    position: fixed;
    bottom: 1.5rem; right: 1.5rem;
    display: flex; align-items: center; gap: 0.6rem;
    background: rgba(255, 255, 255, 0.9);
    backdrop-filter: blur(8px);
    border: 1px solid var(--border);
    padding: 0.4rem 0.8rem;
    border-radius: 100px;
    font-size: 0.85rem; color: var(--ink-muted);
    z-index: 100;
  }
  .nav button { background: none; border: none; color: var(--ink); font-size: 1.1rem; cursor: pointer; padding: 0.2rem 0.5rem; border-radius: 4px; font-family: var(--font); }
  .nav button:hover { background: var(--bg-subtle); }
  .nav button:disabled { color: var(--ink-faint); cursor: not-allowed; }
  .nav-counter { font-variant-numeric: tabular-nums; font-weight: 600; }

  @media print {
    @page { size: 1280px 720px; margin: 0; }
    body { background: white; }
    .nav { display: none; }
    .slide { display: flex !important; page-break-after: always; width: 1280px; min-height: 720px; max-height: 720px; }
  }
</style>
</head>
<body>

<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <defs>
    <symbol id="janus-logo" viewBox="0 0 130 45">
      <g>
        <g>
          <path d="M129.02 19.4401L129.012 19.4474L129.005 19.4552C128.706 19.7585 128.348 19.907 127.901 19.907H119.465L119.453 19.9076C119.019 19.9296 118.626 20.03 118.291 20.2275C118.005 20.3895 117.77 20.5968 117.606 20.8559C117.446 21.0908 117.359 21.3516 117.359 21.6314C117.359 21.9127 117.447 22.1798 117.601 22.4274L117.606 22.4359L117.612 22.4441C117.773 22.6768 118 22.8778 118.274 23.0536L118.291 23.0644L118.308 23.0737C118.639 23.2455 119.026 23.3335 119.453 23.3552L119.465 23.3557H124.402C125.745 23.3936 126.81 23.6983 127.627 24.2414L127.632 24.2444L127.636 24.2473C128.509 24.7966 129.1 25.4207 129.44 26.1112L129.442 26.1169L129.445 26.1226C129.818 26.8233 130 27.5332 130 28.2566C130 28.9587 129.819 29.6694 129.444 30.3926C129.083 31.0719 128.487 31.7 127.63 32.27C126.816 32.7929 125.752 33.0703 124.408 33.0703H124.192L124.157 33.076C124.059 33.0916 123.962 33.0994 123.866 33.0994H116.103C115.653 33.0994 115.28 32.9573 114.962 32.6688C114.663 32.3618 114.516 32.0026 114.516 31.5692C114.516 31.1395 114.67 30.7942 114.984 30.506L114.992 30.4987L115 30.491C115.298 30.1876 115.657 30.0391 116.103 30.0391H124.578C125.015 30.0596 125.419 29.9834 125.754 29.7703C126.053 29.5916 126.299 29.3748 126.463 29.1107L126.468 29.1034L126.472 29.0959C126.622 28.8301 126.706 28.5489 126.706 28.2566C126.706 28.0222 126.609 27.7682 126.482 27.5234C126.325 27.1969 126.077 26.9363 125.754 26.743C125.433 26.5384 125.043 26.4385 124.611 26.4166L124.6 26.416H119.663C118.319 26.3782 117.24 26.0825 116.4 25.5547C115.545 25.0041 114.95 24.396 114.59 23.7381C114.237 23.0366 114.065 22.3356 114.065 21.6314C114.065 20.9504 114.245 20.2708 114.617 19.5884L114.619 19.5845C114.98 18.9055 115.575 18.2869 116.432 17.7359C117.25 17.2098 118.317 16.9137 119.663 16.8758H119.873L119.908 16.8701C120.005 16.8545 120.102 16.8467 120.199 16.8467H127.901C128.348 16.8467 128.706 16.9952 129.005 17.2986L129.012 17.3063L129.02 17.3137C129.335 17.6018 129.488 17.9471 129.488 18.3769C129.488 18.8066 129.335 19.1519 129.02 19.4401Z" fill="var(--fill-0, #000)"/>
          <path d="M103.569 33.9677C102.747 33.9677 101.933 33.8723 101.128 33.6814C100.338 33.4904 99.5793 33.212 98.8525 32.8461C98.1257 32.4642 97.4858 31.963 96.9328 31.3425C96.3798 30.722 96.0796 29.9822 96.0322 29.123V28.1206V18.3255C96.0322 17.88 96.1902 17.514 96.5062 17.2276C96.838 16.9253 97.2251 16.7742 97.6675 16.7742C98.6155 16.8538 99.129 17.3708 99.208 18.3255V28.3832C99.2396 28.8764 99.4213 29.2901 99.7531 29.6242C100.101 29.9424 100.48 30.197 100.891 30.3879C101.317 30.5788 101.752 30.722 102.194 30.8175C102.652 30.9129 103.111 30.9607 103.569 30.9607C104.027 30.9607 104.477 30.9129 104.92 30.8175C105.378 30.722 105.812 30.5788 106.223 30.3879C106.65 30.197 107.029 29.9424 107.361 29.6242C107.708 29.2901 107.898 28.8764 107.93 28.3832V18.3255C107.93 17.88 108.088 17.514 108.404 17.2276C108.735 16.9253 109.122 16.7742 109.565 16.7742C110.513 16.8538 111.034 17.3708 111.129 18.3255V28.1206V29.123C111.082 29.9822 110.774 30.722 110.205 31.3425C109.652 31.963 109.012 32.4642 108.285 32.8461C107.558 33.212 106.792 33.4904 105.986 33.6814C105.196 33.8723 104.39 33.9677 103.569 33.9677Z" fill="var(--fill-0, #000)"/>
          <path d="M85.5365 16.7742C86.3581 16.7742 87.1639 16.8697 87.9539 17.0606C88.7597 17.2515 89.526 17.5379 90.2528 17.9198C90.9796 18.2857 91.6195 18.7789 92.1725 19.3994C92.7413 20.0199 93.0494 20.7598 93.0968 21.6189V22.6213V32.4165C93.002 33.3711 92.4806 33.8882 91.5326 33.9677C91.0902 33.9677 90.7031 33.8246 90.3713 33.5382C90.0553 33.2359 89.8973 32.862 89.8973 32.4165V22.3588C89.8657 21.8656 89.6761 21.4598 89.3285 21.1416C88.9967 20.8075 88.6175 20.545 88.1909 20.3541C87.7801 20.1631 87.3456 20.0199 86.8874 19.9245C86.445 19.829 85.9947 19.7813 85.5365 19.7813C85.0783 19.7813 84.6201 19.829 84.1619 19.9245C83.7195 20.0199 83.285 20.1631 82.8585 20.3541C82.4477 20.545 82.0685 20.8075 81.7209 21.1416C81.3891 21.4598 81.2074 21.8656 81.1758 22.3588V32.4165C81.0968 33.3711 80.5833 33.8882 79.6353 33.9677C79.1929 33.9677 78.8058 33.8246 78.474 33.5382C78.158 33.2359 78 32.862 78 32.4165V22.6213V21.6189C78.0474 20.7598 78.3476 20.0199 78.9006 19.3994C79.4536 18.7789 80.0935 18.2857 80.8203 17.9198C81.5471 17.5379 82.3055 17.2515 83.0954 17.0606C83.9012 16.8697 84.7149 16.7742 85.5365 16.7742Z" fill="var(--fill-0, #000)"/>
          <path d="M64.2053 29.6553L64.4271 28.9628L64.603 28.4135H71.8232L70.7572 25.5083C70.5004 24.7576 70.2436 24.0526 69.9868 23.3934C69.7461 22.716 69.4653 22.1026 69.1443 21.5532C68.8554 21.0039 68.5264 20.711 68.1573 20.6743C67.7721 20.711 67.4271 21.0039 67.1222 21.5532C66.8172 22.1026 66.5364 22.716 66.2796 23.3934C66.0389 24.0526 65.7901 24.7576 65.5334 25.5083L63.2464 32.6494C63.086 33.0339 62.8773 33.3543 62.6206 33.6107C62.3798 33.8487 62.0107 33.9677 61.5132 33.9677C61.0478 33.9677 60.6626 33.7846 60.3577 33.4184C60.0688 33.0522 59.9404 32.6128 59.9725 32.1001C59.9886 31.862 60.0367 31.6423 60.117 31.4409L62.765 23.6406C63.5032 21.5899 64.2415 19.9328 64.9797 18.6693C65.7019 17.4242 66.7611 16.7925 68.1573 16.7742C69.5375 16.7925 70.5887 17.4242 71.3108 18.6693C72.0491 19.8961 72.7873 21.5532 73.5255 23.6406L76.1736 31.4409C76.2538 31.6423 76.3019 31.862 76.318 32.1001C76.3501 32.6128 76.2137 33.0522 75.9087 33.4184C75.6199 33.7846 75.2427 33.9677 74.7773 33.9677C74.2477 33.9677 73.8545 33.8487 73.5978 33.6107C73.357 33.3543 73.1564 33.0339 72.9959 32.6494L72.5386 31.2212H63.7038L63.919 30.5494L64.2053 29.6553Z" fill="var(--fill-0, #000)"/>
          <path d="M50.3107 33.9677C49.4891 33.9677 48.6754 33.8723 47.8696 33.6814C47.0796 33.4904 46.3213 33.212 45.5945 32.8461C44.8677 32.4642 44.2278 31.963 43.6748 31.3425C43.1218 30.722 42.8216 29.9822 42.7742 29.123V28.1206V27.7627C42.7742 27.3172 42.9322 26.9512 43.2482 26.6648C43.58 26.3625 43.9671 26.2114 44.4095 26.2114C45.3575 26.2909 45.871 26.808 45.95 27.7627V28.3832C45.9816 28.8764 46.1633 29.2901 46.4951 29.6242C46.8427 29.9424 47.2218 30.197 47.6326 30.3879C48.0592 30.5788 48.4937 30.722 48.9361 30.8175C49.3943 30.9129 49.8525 30.9607 50.3107 30.9607C50.7689 30.9607 51.2192 30.9129 51.6616 30.8175C52.1198 30.722 52.5543 30.5788 52.9651 30.3879C53.3917 30.197 53.7709 29.9424 54.1027 29.6242C54.4503 29.2901 54.6399 28.8764 54.6715 28.3832V18.3255C54.6715 17.88 54.8295 17.514 55.1455 17.2276C55.4773 16.9253 55.8644 16.7742 56.3068 16.7742C57.2548 16.8538 57.7762 17.3708 57.871 18.3255V28.1206V29.123C57.8236 29.9822 57.5155 30.722 56.9467 31.3425C56.3937 31.963 55.7538 32.4642 55.027 32.8461C54.3002 33.212 53.5339 33.4904 52.7281 33.6814C51.9381 33.8723 51.1323 33.9677 50.3107 33.9677Z" fill="var(--fill-0, #000)"/>
        </g>
        <g>
          <g>
            <path d="M24.3919 0.08689C25.3996 -0.316201 26.4192 0.72841 26.4192 2.17576V41.4365C26.4191 42.8861 25.3996 43.9298 24.3919 43.5244L9.70926 39.6338L18.2366 38.6006C18.7459 38.524 19.2129 38.2503 19.5511 37.831C19.8889 37.4118 20.0761 36.8747 20.0774 36.3183V7.31834C20.0738 6.76381 19.8851 6.22925 19.5472 5.81248C19.2092 5.39569 18.7441 5.12456 18.2366 5.0488L9.63309 3.99802L24.3919 0.08689Z" fill="var(--fill-0, #000)"/>
            <path d="M2.4508 38.8361L16.6061 37.326C17.1168 37.254 17.5848 36.9974 17.9239 36.6033C18.263 36.2092 18.4504 35.7042 18.4517 35.1811V8.41856C18.4481 7.89735 18.2596 7.3949 17.9206 7.00319C17.5817 6.61148 17.115 6.3567 16.6061 6.28551L2.4508 4.76839C2.14811 4.7241 1.83959 4.746 1.54593 4.83261C1.25227 4.91922 0.980265 5.06855 0.748163 5.27056C0.516061 5.47258 0.329232 5.72262 0.200208 6.0039C0.071185 6.28518 0.00295212 6.5912 8.74222e-05 6.90143V36.6936C0.00124097 37.0047 0.0682419 37.312 0.19656 37.5946C0.324877 37.8772 0.51152 38.1286 0.743866 38.3317C0.976212 38.5349 1.24884 38.685 1.54333 38.772C1.83781 38.859 2.14728 38.8809 2.4508 38.8361Z" fill="#FCAD2A"/>
            <path d="M31.871 7.93155L28.0968 7.51864V36.0902L31.871 35.7094V7.93155Z" fill="#013A7D"/>
            <path d="M33.129 8.04932V35.5665C34.1122 35.358 34.8064 34.7995 34.8064 34.0604V9.54775C34.8064 8.81341 34.1122 8.26015 33.129 8.04932Z" fill="#028CDC"/>
          </g>
        </g>
      </g>
    </symbol>
  </defs>
</svg>

<div class="deck">

  <!-- ============================================================
       SLIDE 1 — 2x2 POSITIONING MATRIX
       ============================================================ -->
  <section class="slide active">
    <div class="header-band"></div>
    <div class="logo-block"><svg viewBox="0 0 130 45"><use href="#janus-logo"/></svg></div>

    <div class="eyebrow">Competitor landscape · positioning</div>
    <h2 class="title-lg">Where the built-world AI players sit</h2>
    <p class="lede">Two axes separate the field: how purpose-built a platform is for live building operation, and whether it models the building with rules and control logic or with generative physics simulation. Janus Digital™ sits in the upper-right corner, where generative physics meets whole-building operation.</p>

    <div class="chart-wrap">
      <svg viewBox="0 0 1000 510" role="img" aria-label="2x2 positioning matrix of built-world AI companies">
        <!-- quadrant shading -->
        <rect x="90" y="40" width="435" height="220" fill="#F7F9FA"/>
        <rect x="525" y="40" width="435" height="220" fill="#DBEEFF" opacity="0.5"/>
        <rect x="90" y="260" width="435" height="220" fill="#FFFFFF"/>
        <rect x="525" y="260" width="435" height="220" fill="#F7F9FA"/>
        <!-- grid frame -->
        <rect x="90" y="40" width="870" height="440" fill="none" stroke="#DBE4EA" stroke-width="1"/>
        <line x1="525" y1="40" x2="525" y2="480" stroke="#C5D0D8" stroke-width="1" stroke-dasharray="4 4"/>
        <line x1="90" y1="260" x2="960" y2="260" stroke="#C5D0D8" stroke-width="1" stroke-dasharray="4 4"/>

        <!-- quadrant labels -->
        <text x="108" y="62" font-family="Montserrat" font-size="12" font-weight="700" letter-spacing="0.08em" fill="#94A3B8">ENGINEERING SIMULATION &amp; DATA PLATFORMS</text>
        <text x="952" y="246" text-anchor="end" font-family="Montserrat" font-size="12" font-weight="700" letter-spacing="0.08em" fill="#013A7D">GENERATIVE AUTONOMOUS BUILDING</text>
        <text x="952" y="472" text-anchor="end" font-family="Montserrat" font-size="12" font-weight="700" letter-spacing="0.08em" fill="#94A3B8">BUILDING AUTOMATION INCUMBENTS</text>
        <text x="108" y="472" font-family="Montserrat" font-size="12" font-weight="700" letter-spacing="0.08em" fill="#94A3B8">LEGACY POINT CONTROLS</text>

        <!-- axis arrows -->
        <line x1="90" y1="496" x2="960" y2="496" stroke="#5D676F" stroke-width="1.5"/>
        <polygon points="960,496 951,492 951,500" fill="#5D676F"/>
        <line x1="74" y1="480" x2="74" y2="40" stroke="#5D676F" stroke-width="1.5"/>
        <polygon points="74,40 70,49 78,49" fill="#5D676F"/>
        <text x="90" y="509" font-family="Montserrat" font-size="12.5" fill="#5D676F">Generic / horizontal AI</text>
        <text x="960" y="509" text-anchor="end" font-family="Montserrat" font-size="12.5" font-weight="600" fill="#013A7D">Purpose-built for building operation</text>
        <text x="-480" y="22" transform="rotate(-90)" font-family="Montserrat" font-size="12.5" fill="#5D676F">Rule- &amp; control-based</text>
        <text x="-40" y="22" transform="rotate(-90)" text-anchor="end" font-family="Montserrat" font-size="12.5" font-weight="600" fill="#013A7D">Generative physics simulation</text>

        <!-- competitor points (navy, muted) -->
        <g font-family="Montserrat" font-size="13.5" fill="#013A7D">
          <!-- Palantir -->
          <circle cx="247" cy="190" r="7" fill="#013A7D" opacity="0.55"/>
          <text x="259" y="194" font-weight="600">Palantir</text>
          <!-- Siemens Simcenter -->
          <circle cx="421" cy="119" r="7" fill="#013A7D" opacity="0.55"/>
          <text x="433" y="116" font-weight="600">Siemens Simcenter</text>
          <!-- Altair -->
          <circle cx="351" cy="154" r="7" fill="#013A7D" opacity="0.55"/>
          <text x="333" y="146" text-anchor="end" font-weight="600">Altair</text>
          <!-- BrainBox AI -->
          <circle cx="647" cy="269" r="7" fill="#013A7D" opacity="0.55"/>
          <text x="659" y="273" font-weight="600">BrainBox AI</text>
          <!-- PassiveLogic -->
          <circle cx="786" cy="172" r="7" fill="#013A7D" opacity="0.55"/>
          <text x="774" y="164" text-anchor="end" font-weight="600">PassiveLogic</text>
          <!-- 75F -->
          <circle cx="612" cy="357" r="7" fill="#013A7D" opacity="0.55"/>
          <text x="624" y="361" font-weight="600">75F</text>
          <!-- Honeywell -->
          <circle cx="751" cy="392" r="7" fill="#013A7D" opacity="0.55"/>
          <text x="763" y="396" font-weight="600">Honeywell</text>
          <!-- Azbil -->
          <circle cx="699" cy="427" r="7" fill="#013A7D" opacity="0.55"/>
          <text x="687" y="431" text-anchor="end" font-weight="600">Azbil</text>
          <!-- OpenAI -->
          <circle cx="194" cy="163" r="7" fill="#013A7D" opacity="0.55"/>
          <text x="182" y="167" text-anchor="end" font-weight="600">OpenAI</text>
          <!-- Nvidia -->
          <circle cx="281" cy="93" r="7" fill="#013A7D" opacity="0.55"/>
          <text x="269" y="97" text-anchor="end" font-weight="600">Nvidia</text>
        </g>

        <!-- Smart IoT category marker (hollow = category, not a vendor) -->
        <circle cx="560" cy="393" r="7" fill="#FFFFFF" stroke="#013A7D" stroke-width="2"/>
        <text x="548" y="397" text-anchor="end" font-family="Montserrat" font-size="13.5" font-weight="600" fill="#013A7D">Smart IoT*</text>

        <!-- Janus hero -->
        <circle cx="882" cy="84" r="22" fill="#DBEEFF"/>
        <circle cx="882" cy="84" r="11" fill="#013A7D"/>
        <circle cx="882" cy="84" r="11" fill="none" stroke="#FCB745" stroke-width="3"/>
        <text x="855" y="70" text-anchor="end" font-family="Montserrat" font-size="15" font-weight="700" fill="#013A7D">Janus Digital HGTFT</text>
        <text x="855" y="89" text-anchor="end" font-family="Montserrat" font-size="11.5" fill="#21456F">Generative · cold-start · heterogeneous</text>
      </svg>
    </div>

    <p class="footer-note">Janus Digital is differentiated from nearest-neighbour PassiveLogic by cold-start, heterogeneous, whole-building modelling.  *Smart IoT is a category, not a single vendor.</p>
    <p class="copyright">© Copyright Janus Digital Singapore Pte. Ltd, 2026</p>
  </section>

  <!-- ============================================================
       SLIDE 2 — CAPABILITY COMPARISON MATRIX
       ============================================================ -->
  <section class="slide">
    <div class="header-band"></div>
    <div class="logo-block"><svg viewBox="0 0 130 45"><use href="#janus-logo"/></svg></div>

    <div class="eyebrow">Competitor landscape · capabilities</div>
    <h2 class="title-lg">Capability comparison</h2>
    <p class="lede">Six capabilities that matter for generative building operation. Janus Digital™ is the only platform that combines all six: it models heterogeneous multiphysics systems, simulates operation generatively, and cold-starts without historical project data.</p>

    <table class="cap-table">
      <thead>
        <tr>
          <th class="firstcol">Platform</th>
          <th>Built for<br>building operation</th>
          <th>Physics-<br>based</th>
          <th>Generative<br>simulation</th>
          <th>Cold-start<br>(no history)</th>
          <th>Heterogeneous<br>multiphysics</th>
          <th>Autonomous<br>control</th>
          <th>Agnostic across<br>BMS, IoT &amp; sensors</th>
        </tr>
      </thead>
      <tbody>
        <tr class="janus">
          <td class="name">Janus Digital HGTFT <span>Building Generative Operation Simulator</span></td>
          <td><span class="mark m-full">●</span></td>
          <td><span class="mark m-full">●</span></td>
          <td><span class="mark m-full">●</span></td>
          <td><span class="mark m-full">●</span></td>
          <td><span class="mark m-full">●</span></td>
          <td><span class="mark m-full">●</span></td>
          <td><span class="mark m-full">●</span></td>
        </tr>
        <tr>
          <td class="name">PassiveLogic <span>Physics-based autonomy (Hive / Quantum)</span></td>
          <td><span class="mark m-full">●</span></td>
          <td><span class="mark m-full">●</span></td>
          <td><span class="mark m-full">●</span></td>
          <td><span class="mark m-part">◐</span></td>
          <td><span class="mark m-full">●</span></td>
          <td><span class="mark m-full">●</span></td>
          <td><span class="mark m-part">◐</span></td>
        </tr>
        <tr>
          <td class="name">BrainBox AI <span>Cloud ML HVAC optimisation + ARIA</span></td>
          <td><span class="mark m-full">●</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-part">◐</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-part">◐</span></td>
          <td><span class="mark m-full">●</span></td>
          <td><span class="mark m-part">◐</span></td>
        </tr>
        <tr>
          <td class="name">Honeywell <span>BMS / Forge building suite</span></td>
          <td><span class="mark m-full">●</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-part">◐</span></td>
          <td><span class="mark m-part">◐</span></td>
          <td><span class="mark m-full">●</span></td>
          <td><span class="mark m-part">◐</span></td>
        </tr>
        <tr>
          <td class="name">Azbil <span>Building automation &amp; control</span></td>
          <td><span class="mark m-full">●</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-part">◐</span></td>
          <td><span class="mark m-part">◐</span></td>
          <td><span class="mark m-full">●</span></td>
          <td><span class="mark m-none">○</span></td>
        </tr>
        <tr>
          <td class="name">75F <span>IoT BMS for commercial HVAC / lighting</span></td>
          <td><span class="mark m-full">●</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-part">◐</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-full">●</span></td>
          <td><span class="mark m-none">○</span></td>
        </tr>
        <tr>
          <td class="name">Smart IoT* <span>Connected-sensor / edge building category</span></td>
          <td><span class="mark m-full">●</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-part">◐</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-part">◐</span></td>
          <td><span class="mark m-none">○</span></td>
        </tr>
        <tr>
          <td class="name">Siemens Simcenter <span>Engineering simulation (CAE) + PhysicsAI</span></td>
          <td><span class="mark m-part">◐</span></td>
          <td><span class="mark m-full">●</span></td>
          <td><span class="mark m-part">◐</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-part">◐</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-none">○</span></td>
        </tr>
        <tr>
          <td class="name">Altair <span>Engineering simulation + PhysicsAI</span></td>
          <td><span class="mark m-part">◐</span></td>
          <td><span class="mark m-full">●</span></td>
          <td><span class="mark m-part">◐</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-part">◐</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-none">○</span></td>
        </tr>
        <tr>
          <td class="name">Nvidia <span>Compute + PhysicsNeMo / Omniverse infrastructure</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-full">●</span></td>
          <td><span class="mark m-full">●</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-part">◐</span></td>
          <td><span class="mark m-part">◐</span></td>
          <td><span class="mark m-part">◐</span></td>
        </tr>
        <tr>
          <td class="name">Palantir <span>Horizontal data &amp; AI platform (Foundry / AIP)</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-part">◐</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-part">◐</span></td>
          <td><span class="mark m-part">◐</span></td>
          <td><span class="mark m-full">●</span></td>
        </tr>
        <tr>
          <td class="name">OpenAI <span>General-purpose foundation models (GPT)</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-part">◐</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-none">○</span></td>
          <td><span class="mark m-none">○</span></td>
        </tr>
      </tbody>
    </table>

    <div class="cap-legend">
      <span><span class="mark m-full">●</span> &nbsp;Full capability</span>
      <span><span class="mark m-part">◐</span> &nbsp;Partial / adjacent</span>
      <span><span class="mark m-none">○</span> &nbsp;Limited or absent</span>
      <span style="font-style:italic;">* Smart IoT is a category, not a single vendor</span>
    </div>

    <p class="copyright">© Copyright Janus Digital Singapore Pte. Ltd, 2026</p>
  </section>

  <!-- ============================================================
       SLIDE 3 — CATEGORY LANDSCAPE MAP
       ============================================================ -->
  <section class="slide">
    <div class="header-band"></div>
    <div class="logo-block"><svg viewBox="0 0 130 45"><use href="#janus-logo"/></svg></div>

    <div class="eyebrow">Competitor landscape · categories</div>
    <h2 class="title-lg">The field by category</h2>
    <p class="lede">The same players group into five categories by what they were built to do. Janus Digital™ defines the generative-operation category alongside PassiveLogic, distinct from the automation incumbents, HVAC optimisers, engineering simulators, and horizontal data platforms.</p>

    <div class="map-grid">
      <div class="bucket">
        <div class="bk-title">Building automation &amp; smart IoT</div>
        <div class="bk-sub">BMS, controls and connected-sensor systems running today's buildings.</div>
        <div class="co">Honeywell</div>
        <div class="co">Azbil</div>
        <div class="co">75F</div>
        <div class="co">Smart IoT</div>
      </div>

      <div class="bucket">
        <div class="bk-title">HVAC AI optimisers</div>
        <div class="bk-sub">Cloud machine learning layered onto existing HVAC to cut energy.</div>
        <div class="co">BrainBox AI</div>
      </div>

      <div class="bucket">
        <div class="bk-title">Engineering simulation</div>
        <div class="bk-sub">Physics-based CAE for design and component engineering, not live operation.</div>
        <div class="co">Siemens Simcenter</div>
        <div class="co">Altair</div>
      </div>

      <div class="bucket">
        <div class="bk-title">Horizontal AI, data &amp; infrastructure</div>
        <div class="bk-sub">General-purpose AI, data and compute, not building-specific.</div>
        <div class="co">Palantir</div>
        <div class="co">OpenAI</div>
        <div class="co">Nvidia</div>
      </div>

      <div class="bucket janus">
        <div class="bk-title">Generative building operation</div>
        <div class="bk-sub">Physics-grounded models that simulate and run the whole building.</div>
        <div class="co hero">Janus Digital HGTFT</div>
        <div class="co">PassiveLogic</div>
      </div>
    </div>

    <p class="footer-note">Incumbents control; optimisers tune; simulators design. Janus Digital generates the operation of the whole building.</p>
    <p class="copyright">© Copyright Janus Digital Singapore Pte. Ltd, 2026</p>
  </section>

</div>

<div class="nav">
  <button id="prev" aria-label="Previous slide">←</button>
  <span class="nav-counter"><span id="cur">1</span> / <span id="total">3</span></span>
  <button id="next" aria-label="Next slide">→</button>
</div>

<script>
(function() {
  const slides = document.querySelectorAll('.slide');
  const total = slides.length;
  const counterCur = document.getElementById('cur');
  const counterTotal = document.getElementById('total');
  const btnPrev = document.getElementById('prev');
  const btnNext = document.getElementById('next');
  let idx = 0;
  counterTotal.textContent = total;
  function show(n) {
    n = Math.max(0, Math.min(total - 1, n));
    slides.forEach((s, i) => s.classList.toggle('active', i === n));
    idx = n;
    counterCur.textContent = idx + 1;
    btnPrev.disabled = idx === 0;
    btnNext.disabled = idx === total - 1;
    window.scrollTo(0, 0);
    history.replaceState(null, '', '#' + (idx + 1));
  }
  btnPrev.addEventListener('click', () => show(idx - 1));
  btnNext.addEventListener('click', () => show(idx + 1));
  document.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') { e.preventDefault(); show(idx + 1); }
    else if (e.key === 'ArrowLeft' || e.key === 'PageUp') { e.preventDefault(); show(idx - 1); }
    else if (e.key === 'Home') { show(0); }
    else if (e.key === 'End') { show(total - 1); }
  });
  const hashNum = parseInt(location.hash.replace('#', ''), 10);
  if (hashNum && hashNum >= 1 && hashNum <= total) { show(hashNum - 1); } else { show(0); }
})();
</script>

</body>
</html>

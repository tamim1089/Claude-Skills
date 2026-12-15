---
theme: default
background: '#F3F0E8'
class: unda-deck
transition: none
aspectRatio: '16/9'
canvasWidth: 1920
title: Unda technical brief
info: |
  Three technical presentation slides derived only from
  brand/unda-aesthetics/examples/report.tex.

  The report is a short aesthetics test, not a full technical report.
  Its figure is TikZ/PGFPlots code inside report.tex and uses the house
  style from brand/unda-aesthetics/references/.
---

<section class="slide slide-1">
  <header class="top">
    <div class="brand">
      <img src="/logo-removebg-preview.png" class="mark" />
      <span class="wordmark">Unda</span>
    </div>
    <div class="meta">Received power / 01</div>
  </header>
  <main class="opening-grid">
    <div class="copy">
      <div class="status">Modelled constraint</div>
      <h1>Received power is the first limit.</h1>
      <p class="lede">
        The tag borrows the wave, not the connection. Received power falls
        with the square of distance, and a backscattered signal pays that
        loss twice.
      </p>
      <div class="datum">
        <b>2.44 GHz · 1 m</b>
        <span>about 40.2 dB free-space loss</span>
      </div>
    </div>
    <svg class="diagram" viewBox="0 0 840 520" aria-label="Simple room sensing geometry">
      <defs>
        <marker id="arrow-o" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto">
          <path d="M0 0 L9 4.5 L0 9 Z" fill="#9E4A2C"/>
        </marker>
      </defs>
      <path d="M112 397 L112 150 L420 70 L730 155 L730 405 Z"
            fill="none" stroke="#191816" stroke-width="2"/>
      <path d="M112 150 L420 230 L730 155"
            fill="none" stroke="#191816" stroke-width="1.2" opacity=".65"/>
      <path d="M420 70 L420 230 L420 430"
            fill="none" stroke="#191816" stroke-width="1.1" opacity=".45"/>
      <rect x="380" y="59" width="80" height="28" rx="10"
            fill="#F3F0E8" stroke="#191816" stroke-width="2"/>
      <image href="/logo-removebg-preview.png"
             x="411" y="66" width="18" height="14" />
      <path d="M420 89 L230 393" stroke="#9E4A2C" stroke-width="2.3"
            stroke-dasharray="10 13" marker-end="url(#arrow-o)" fill="none"/>
      <path d="M420 89 L430 388" stroke="#9E4A2C" stroke-width="2.3"
            stroke-dasharray="10 13" marker-end="url(#arrow-o)" fill="none"/>
      <path d="M420 89 L644 396" stroke="#9E4A2C" stroke-width="2.3"
            stroke-dasharray="10 13" marker-end="url(#arrow-o)" fill="none"/>
      <circle cx="230" cy="393" r="6.5" fill="#9E4A2C"/>
      <circle cx="430" cy="388" r="6.5" fill="#9E4A2C"/>
      <circle cx="644" cy="396" r="6.5" fill="#9E4A2C"/>
      <path d="M260 358 H555" stroke="#191816" stroke-width="4" stroke-linecap="round"/>
      <path d="M323 349 q50 -25 102 0" fill="none" stroke="#191816" stroke-width="2"/>
      <rect x="560" y="226" width="104" height="84" fill="none" stroke="#191816" stroke-width="1.5"/>
      <rect x="161" y="225" width="62" height="94" fill="none" stroke="#191816" stroke-width="1.5"/>
      <text x="460" y="54" font-size="18" fill="#191816">ceiling node</text>
      <text x="560" y="210" font-size="16" fill="#191816">room surface</text>
      <text x="291" y="337" font-size="16" fill="#191816">body / motion</text>
    </svg>
  </main>
</section>

---

<section class="slide slide-2">
  <header class="top">
    <div class="brand small">
      <img src="/logo-removebg-preview.png" class="mark" />
      <span class="wordmark">Unda</span>
    </div>
    <div class="meta">Backscatter path / 02</div>
  </header>
  <div class="title-block">
    <div class="status">Mechanism</div>
    <h1>One path loss becomes two.</h1>
    <p class="lede short">
      The carrier first reaches the tag. The reflected copy then has to
      travel from the tag to the receiver.
    </p>
  </div>
  <div class="equations">
    <div class="eq">
      <span class="eq-label">Friis term</span>
      <div class="math"><span class="katex"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>P</mi><mi>r</mi></msub><mo>=</mo><msub><mi>P</mi><mi>t</mi></msub><msub><mi>G</mi><mi>t</mi></msub><msub><mi>G</mi><mi>r</mi></msub><msup><mrow><mo fence="true">(</mo><mfrac><mi>λ</mi><mrow><mn>4</mn><mi>π</mi><mi>d</mi></mrow></mfrac><mo fence="true">)</mo></mrow><mn>2</mn></msup></mrow><annotation encoding="application/x-tex">P_r = P_t G_t G_r\left(\frac{\lambda}{4\pi d}\right)^2</annotation></semantics></math></span></div>
      <p>Received power falls with distance.</p>
    </div>
    <svg class="path" viewBox="0 0 900 420" aria-label="Backscatter two-path diagram">
      <defs>
        <marker id="arrow2" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto">
          <path d="M0 0 L9 4.5 L0 9 Z" fill="#9E4A2C"/>
        </marker>
      </defs>
      <line x1="90" y1="310" x2="810" y2="310" stroke="#191816" stroke-width="1.5" opacity=".35"/>
      <g transform="translate(100 220)">
        <rect x="0" y="22" width="108" height="68" fill="#F3F0E8" stroke="#191816" stroke-width="2"/>
        <line x1="54" y1="22" x2="54" y2="0" stroke="#191816" stroke-width="2"/>
        <circle cx="54" cy="0" r="6" fill="#191816"/>
        <text x="54" y="125" text-anchor="middle" font-size="18" fill="#191816">access point</text>
      </g>
      <g transform="translate(394 218)">
        <rect x="0" y="22" width="116" height="76" rx="14" fill="#F3F0E8" stroke="#191816" stroke-width="2"/>
        <path d="M28 60 H88" stroke="#9E4A2C" stroke-width="6" stroke-linecap="round"/>
        <text x="58" y="132" text-anchor="middle" font-size="18" fill="#191816">tag</text>
      </g>
      <g transform="translate(700 220)">
        <rect x="0" y="22" width="102" height="70" fill="#F3F0E8" stroke="#191816" stroke-width="2"/>
        <circle cx="51" cy="57" r="15" fill="none" stroke="#191816" stroke-width="2"/>
        <text x="51" y="126" text-anchor="middle" font-size="18" fill="#191816">receiver</text>
      </g>
      <path d="M210 244 C270 166 340 166 394 243" fill="none"
            stroke="#9E4A2C" stroke-width="3" marker-end="url(#arrow2)"/>
      <path d="M510 244 C576 170 649 173 702 250" fill="none"
            stroke="#9E4A2C" stroke-width="3" stroke-dasharray="9 11"
            marker-end="url(#arrow2)"/>
      <text x="302" y="148" text-anchor="middle" font-size="20" fill="#191816">first distance loss</text>
      <text x="610" y="148" text-anchor="middle" font-size="20" fill="#191816">second distance loss</text>
    </svg>
    <div class="eq">
      <span class="eq-label">Reflection coefficient</span>
      <div class="math"><span class="katex"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi mathvariant="normal">Γ</mi><mo>=</mo><mstyle scriptlevel="0" displaystyle="true"><mfrac><mrow><msub><mi>Z</mi><mi>L</mi></msub><mo>−</mo><msubsup><mi>Z</mi><mi>a</mi><mo lspace="0em" rspace="0em">∗</mo></msubsup></mrow><mrow><msub><mi>Z</mi><mi>L</mi></msub><mo>+</mo><msub><mi>Z</mi><mi>a</mi></msub></mrow></mfrac></mstyle></mrow><annotation encoding="application/x-tex">\Gamma=\dfrac{Z_L-Z_a^{*}}{Z_L+Z_a}</annotation></semantics></math></span></div>
      <p>The antenna load changes the reflected copy.</p>
    </div>
  </div>
</section>

---

<section class="slide slide-3">
  <header class="top">
    <div class="brand small">
      <img src="/logo-removebg-preview.png" class="mark" />
      <span class="wordmark">Unda</span>
    </div>
    <div class="meta">Modelled evidence / 03</div>
  </header>
  <div class="evidence-grid">
    <div class="evidence-copy">
      <div class="status">Short test document</div>
      <h1>A small model, not a product claim.</h1>
      <p class="lede short">
        The source report is only a visual-system test. It contains one modelled
        received-power figure and a two-row energy table.
      </p>
      <div class="note">
        <b>Figure method</b>
        <span>TikZ / PGFPlots inside <code>report.tex</code></span>
      </div>
    </div>
    <div class="plot-wrap">
      <svg class="plot" viewBox="0 0 900 570" aria-label="Modelled received power plot">
        <line x1="105" y1="482" x2="820" y2="482" stroke="#191816" stroke-width="2"/>
        <line x1="105" y1="70" x2="105" y2="482" stroke="#191816" stroke-width="2"/>
        <g stroke="#8A857B" stroke-width="1" opacity=".42">
          <line x1="105" y1="400" x2="820" y2="400"/>
          <line x1="105" y1="318" x2="820" y2="318"/>
          <line x1="105" y1="236" x2="820" y2="236"/>
          <line x1="105" y1="154" x2="820" y2="154"/>
          <line x1="264" y1="70" x2="264" y2="482"/>
          <line x1="423" y1="70" x2="423" y2="482"/>
          <line x1="582" y1="70" x2="582" y2="482"/>
          <line x1="741" y1="70" x2="741" y2="482"/>
        </g>
        <path d="M105 151 C184 228 264 273 344 307 C424 341 503 366 582 388 C661 406 741 422 820 436"
              fill="none" stroke="#9E4A2C" stroke-width="4"/>
        <path d="M105 151 C184 201 264 232 344 257 C424 280 503 298 582 312 C661 325 741 337 820 347"
              fill="none" stroke="#191816" stroke-width="3"/>
        <g fill="#9E4A2C">
          <circle cx="105" cy="151" r="6"/>
          <circle cx="264" cy="273" r="6"/>
          <circle cx="423" cy="341" r="6"/>
          <circle cx="582" cy="388" r="6"/>
          <circle cx="741" cy="422" r="6"/>
        </g>
        <text x="124" y="108" font-size="22" fill="#191816">received power falls with distance</text>
        <text x="610" y="379" font-size="19" fill="#9E4A2C">-30 log10(d)</text>
        <text x="610" y="304" font-size="19" fill="#191816">-20 log10(d)</text>
        <text x="455" y="545" font-size="22" text-anchor="middle" fill="#191816">distance d (m)</text>
        <text x="36" y="276" font-size="22" text-anchor="middle" fill="#191816" transform="rotate(-90 36 276)">received power (dBm)</text>
        <text x="105" y="511" font-size="16" text-anchor="middle" fill="#191816">1</text>
        <text x="264" y="511" font-size="16" text-anchor="middle" fill="#191816">3</text>
        <text x="423" y="511" font-size="16" text-anchor="middle" fill="#191816">5</text>
        <text x="582" y="511" font-size="16" text-anchor="middle" fill="#191816">7</text>
        <text x="741" y="511" font-size="16" text-anchor="middle" fill="#191816">9</text>
      </svg>
    </div>
    <div class="data-strip">
      <div><b>1 m</b><span>10.0 µW</span></div>
      <div><b>3 m</b><span>1.1 µW</span></div>
      <div><b>status</b><span>modelled</span></div>
    </div>
  </div>
</section>


# app.py
import streamlit as st

st.set_page_config(page_title="Landing Page", page_icon="🚀", layout="wide")

HTML = """
<style>
  /* Reset & base */
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body { height: 100%; }
  body {
    font-family: system-ui, -apple-system, Segoe UI, Roboto, Inter, Arial, sans-serif;
    color: #0f172a; background: #0b1020; line-height: 1.6;
  }
  a { color: inherit; text-decoration: none; }
  img { max-width: 100%; display: block; }

  /* Layout wrapper to remove Streamlit padding */
  .app-wrapper {
    position: relative; width: 100%; min-height: 100vh; overflow-x: hidden;
  }
  /* Hide default Streamlit header/footer gaps */
  header, footer { display: none !important; }
  .block-container { padding: 0 !important; }

  /* Utility */
  .container { max-width: 1200px; margin: 0 auto; padding: 24px; }
  .btn {
    display: inline-flex; align-items: center; justify-content: center;
    padding: 14px 20px; border-radius: 12px; font-weight: 600; cursor: pointer;
    background: #5b8cff; color: white; border: 1px solid rgba(255,255,255,0.1);
    transition: transform .08s ease, box-shadow .2s ease, background .2s ease;
    box-shadow: 0 10px 30px rgba(91,140,255,0.3);
  }
  .btn:hover { transform: translateY(-1px); box-shadow: 0 16px 40px rgba(91,140,255,0.35); }
  .btn.secondary { background: transparent; color: #e2e8f0; border-color: rgba(226,232,240,0.2); }
  .muted { color: #a3aed0; }

  /* Gradient background accents */
  .bg-gradient {
    position: absolute; inset: -20% -10% auto -10%;
    height: 60vh; z-index: -1; filter: blur(60px);
    background:
      radial-gradient(40% 50% at 20% 30%, rgba(91,140,255,.25), rgba(0,0,0,0)),
      radial-gradient(35% 40% at 80% 20%, rgba(109,221,245,.25), rgba(0,0,0,0)),
      radial-gradient(45% 55% at 50% 70%, rgba(186,85,211,.18), rgba(0,0,0,0));
  }

  /* Nav */
  .nav { position: sticky; top: 0; backdrop-filter: blur(10px);
         border-bottom: 1px solid rgba(148,163,184,0.15);
         background: rgba(11,16,32,0.6); z-index: 50; }
  .nav-inner { display: flex; align-items: center; justify-content: space-between; padding: 16px 24px; }
  .brand { display: flex; align-items: center; gap: 10px; font-weight: 800; color: #e2e8f0; letter-spacing: .3px; }
  .brand-badge { width: 36px; height: 36px; border-radius: 10px; display: grid; place-items: center;
                 background: linear-gradient(135deg,#5b8cff,#6dddf5); color: #0b1020; font-weight: 900; }

  .nav-links { display: flex; gap: 18px; }
  .nav-links a { padding: 10px 12px; color: #cbd5e1; border-radius: 8px; border: 1px solid transparent; }
  .nav-links a:hover { border-color: rgba(148,163,184,0.25); color: #e2e8f0; }

  /* Hero */
  .hero { padding: 96px 24px 48px; position: relative; }
  .hero-grid { display: grid; grid-template-columns: 1.2fr 1fr; gap: 40px; align-items: center; }
  .eyebrow { display: inline-block; padding: 6px 10px; border-radius: 999px; font-size: 12px; letter-spacing: .4px;
             color: #cbd5e1; border: 1px solid rgba(148,163,184,0.3); background: rgba(148,163,184,0.06); }
  .title { font-size: clamp(36px, 6vw, 64px); line-height: 1.05; font-weight: 900;
           background: linear-gradient(180deg,#fff,#dbeafe);
           -webkit-background-clip: text; background-clip: text; color: transparent; margin: 16px 0 14px; }
  .subtitle { font-size: clamp(16px, 2.1vw, 20px); color: #b6c1d9; max-width: 58ch; }
  .cta-row { display: flex; gap: 12px; margin-top: 26px; flex-wrap: wrap; }

  /* Social proof */
  .logos { display: grid; grid-template-columns: repeat(5,1fr); gap: 20px; opacity: .85; margin-top: 34px; }
  .logo { height: 40px; border-radius: 10px; border: 1px dashed rgba(148,163,184,.25); display: grid; place-items: center; color: #9aa7c3; }

  /* Feature cards */
  .section { padding: 72px 24px; }
  .features { display: grid; grid-template-columns: repeat(3,1fr); gap: 18px; }
  .card {
    background: linear-gradient(180deg, rgba(255,255,255,0.06), rgba(255,255,255,0.02));
    border: 1px solid rgba(148,163,184,0.16); border-radius: 16px; padding: 20px;
    transition: transform .08s ease, border-color .2s ease, background .25s ease;
  }
  .card:hover { transform: translateY(-2px); border-color: rgba(148,163,184,0.28); }
  .card h3 { color: #e5eaf4; margin-bottom: 6px; font-size: 18px; }
  .card p { color: #a9b5cf; font-size: 14px; }

  /* Pricing */
  .pricing { display: grid; grid-template-columns: repeat(3,1fr); gap: 18px; align-items: stretch; }
  .price-card { background: rgba(255,255,255,0.04); border: 1px solid rgba(148,163,184,0.16);
                border-radius: 16px; padding: 22px; display: grid; align-content: start; gap: 12px; }
  .price { font-size: 36px; font-weight: 900; color: #f1f5f9; }
  .line { height: 1px; background: linear-gradient(90deg, rgba(148,163,184,.0), rgba(148,163,184,.25), rgba(148,163,184,.0)); }

  /* Form (n8n webhook) */
  .form-wrap { background: rgba(255,255,255,0.04); border: 1px solid rgba(148,163,184,0.16); border-radius: 16px; padding: 24px; }
  form { display: grid; gap: 14px; }
  label { font-size: 14px; color: #cbd5e1; }
  input, textarea {
    width: 100%; padding: 12px 14px; background: rgba(2,6,23,0.5); color: #e2e8f0;
    border: 1px solid rgba(148,163,184,0.2); border-radius: 12px; outline: none;
  }
  input:focus, textarea:focus { border-color: #5b8cff; box-shadow: 0 0 0 3px rgba(91,140,255,.15); }
  .row { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
  /* Honeypot */
  .hp { position: absolute; left: -5000px; opacity: 0; height: 0; width: 0; }

  /* Footer */
  .footer { padding: 28px 24px; border-top: 1px solid rgba(148,163,184,0.16); color: #9fb0cf; text-align: center; }

  /* Responsive */
  @media (max-width: 980px) {
    .hero-grid { grid-template-columns: 1fr; }
    .features, .pricing { grid-template-columns: 1fr; }
    .logos { grid-template-columns: repeat(3,1fr); }
    .row { grid-template-columns: 1fr; }
  }
</style>

<div class="app-wrapper">

  <div class="bg-gradient"></div>

  <!-- NAV -->
  <nav class="nav">
    <div class="container nav-inner">
      <div class="brand">
        <div class="brand-badge">AI</div>
        <span>Acme Intelligence</span>
      </div>
      <div class="nav-links">
        <a href="#features">Features</a>
        <a href="#pricing">Pricing</a>
        <a href="#contact">Contact</a>
      </div>
    </div>
  </nav>

  <!-- HERO -->
  <section class="hero">
    <div class="container hero-grid">
      <div>
        <span class="eyebrow">Built with speed & simplicity</span>
        <h1 class="title">Launch smarter. Convert faster.</h1>
        <p class="subtitle">A minimal, blazing-fast landing page that pipes your leads straight to n8n. No bloat, no fuss—just results.</p>
        <div class="cta-row">
          <a class="btn" href="#contact">Get Early Access</a>
          <a class="btn secondary" href="#features">See Features</a>
        </div>
        <div class="logos">
          <div class="logo">Nova</div>
          <div class="logo">Orbit</div>
          <div class="logo">Pulse</div>
          <div class="logo">Globe</div>
          <div class="logo">Quantum</div>
        </div>
      </div>
      <div>
        <div class="form-wrap">
          <h2 style="color:#e2e8f0; font-size:22px; margin-bottom:10px;">Get the demo link</h2>
          <p class="muted" style="margin-bottom:14px;">Drop your details—our n8n flow will email you the demo in minutes.</p>

          <!-- POST directly to n8n webhook without JS; uses hidden iframe to avoid leaving page -->
          <iframe name="hidden_iframe" style="display:none;"></iframe>
          <form action="https://YOUR-N8N-DOMAIN/webhook/XXXXXX" method="POST" target="hidden_iframe" id="hero-form" aria-label="Demo request form">
            <!-- Honeypot -->
            <input class="hp" type="text" name="website" tabindex="-1" autocomplete="off">
            <div class="row">
              <div>
                <label for="name">Full name</label>
                <input id="name" name="name" type="text" placeholder="Jane Doe" required>
              </div>
              <div>
                <label for="email">Work email</label>
                <input id="email" name="email" type="email" placeholder="jane@company.com" required>
              </div>
            </div>
            <label for="company">Company</label>
            <input id="company" name="company" type="text" placeholder="Acme Inc.">
            <label for="message">What are you building?</label>
            <textarea id="message" name="message" rows="4" placeholder="A short note helps us tailor the demo."></textarea>

            <!-- Helpful metadata -->
            <input type="hidden" name="page" value="hero-form">
            <input type="hidden" name="source" value="streamlit-landing">
            <button class="btn" type="submit">Request Demo</button>
            <p class="muted" style="font-size:12px;">By submitting, you agree to our terms. We’ll never spam.</p>
          </form>
        </div>
      </div>
    </div>
  </section>

  <!-- FEATURES -->
  <section class="section" id="features">
    <div class="container">
      <h2 style="color:#e2e8f0; font-size:28px; margin-bottom:14px;">Why teams switch to Acme</h2>
      <p class="muted" style="margin-bottom:18px;">Less code to maintain. More signals to automate. Perfect for high-velocity launches.</p>
      <div class="features">
        <div class="card">
          <h3>Instant n8n capture</h3>
          <p>Native HTML form posts straight into your n8n workflow—zero JS required.</p>
        </div>
        <div class="card">
          <h3>Privacy-first</h3>
          <p>No trackers, no external fonts. Lighthouse loves it, legal does too.</p>
        </div>
        <div class="card">
          <h3>Design that converts</h3>
          <p>Clean, accessible UI with subtle depth and motion that keeps focus on action.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- PRICING -->
  <section class="section" id="pricing">
    <div class="container">
      <h2 style="color:#e2e8f0; font-size:28px; margin-bottom:14px;">Simple pricing</h2>
      <p class="muted" style="margin-bottom:18px;">Start free. Scale as you grow.</p>
      <div class="pricing">
        <div class="price-card">
          <h3 style="color:#e9eef8;">Starter</h3>
          <div class="price">$0</div>
          <p class="muted">HTML + CSS landing, n8n webhook, email notifications.</p>
          <div class="line"></div>
          <a class="btn secondary" href="#contact">Get Started</a>
        </div>
        <div class="price-card" style="background: rgba(91,140,255,0.08); border-color: rgba(91,140,255,0.35);">
          <h3 style="color:#e9eef8;">Growth</h3>
          <div class="price">$29</div>
          <p class="muted">Multiple lead forms, tags, UTM capture, CRM handoff.</p>
          <div class="line"></div>
          <a class="btn" href="#contact">Choose Growth</a>
        </div>
        <div class="price-card">
          <h3 style="color:#e9eef8;">Scale</h3>
          <div class="price">$99</div>
          <p class="muted">A/B variants, webhooks per funnel, priority automation support.</p>
          <div class="line"></div>
          <a class="btn secondary" href="#contact">Talk to Sales</a>
        </div>
      </div>
    </div>
  </section>

  <!-- CONTACT / SECOND FORM -->
  <section class="section" id="contact">
    <div class="container">
      <h2 style="color:#e2e8f0; font-size:28px; margin-bottom:14px;">Contact us</h2>
      <p class="muted" style="margin-bottom:18px;">Prefer email? Fill this quick form—n8n routes it to the right human.</p>

      <iframe name="hidden_iframe_2" style="display:none;"></iframe>
      <div class="form-wrap">
        <form action="https://YOUR-N8N-DOMAIN/webhook/XXXXXX" method="POST" target="hidden_iframe_2" aria-label="Contact form">
          <input class="hp" type="text" name="url" tabindex="-1" autocomplete="off">
          <div class="row">
            <div>
              <label for="c-name">Name</label>
              <input id="c-name" name="name" type="text" placeholder="John Smith" required>
            </div>
            <div>
              <label for="c-email">Email</label>
              <input id="c-email" name="email" type="email" placeholder="john@company.com" required>
            </div>
          </div>
          <label for="c-subject">Subject</label>
          <input id="c-subject" name="subject" type="text" placeholder="Partnership / Demo / Support" required>
          <label for="c-message">Message</label>
          <textarea id="c-message" name="message" rows="5" placeholder="Tell us a bit more…" required></textarea>

          <input type="hidden" name="page" value="contact-form">
          <input type="hidden" name="source" value="streamlit-landing">
          <button class="btn" type="submit">Send Message</button>
          <span class="muted" style="font-size:12px;">We’ll reply within one business day.</span>
        </form>
      </div>
    </div>
  </section>

  <!-- FOOTER -->
  <div class="footer">
    © <span id="year"></span> Acme Intelligence — All rights reserved.
  </div>
</div>

<script>
  // Pure HTML/CSS requested; using only minimal inline script for year stamp is optional.
  // If you want truly zero JS, remove this <script> and hardcode the year.
  document.getElementById('year').textContent = new Date().getFullYear();
</script>
"""

st.markdown(HTML, unsafe_allow_html=True)

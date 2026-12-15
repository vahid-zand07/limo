# views.py — Panel & Group UI
# Static documents: sign-in, console and the public group page.
#
# The logo is embedded so the service needs no external asset host.
LOGO_B64 = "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"

LOGIN_HTML = r"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="icon" type="image/png" href="data:image/png;base64,__LOGO_B64__">
<title>ورود · Edge Panel</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@tabler/icons-webfont@3.19.0/dist/tabler-icons.min.css">
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{--bg:#060f1d;--card:rgba(10,22,40,0.9);--accent:#3B82F6;--text:#E8F4FF;--dim:#3D6B8E;--mid:#7BAED4;--border:rgba(59,130,246,0.2)}
html,body{height:100%;overflow:hidden}
body{font-family:'Vazirmatn',sans-serif;background:var(--bg);display:flex;align-items:center;justify-content:center;padding:20px}
.bg{position:fixed;inset:0;background:radial-gradient(ellipse 80% 60% at 50% 0%,rgba(59,130,246,0.1),transparent 70%),var(--bg);z-index:0}
.grid{position:fixed;inset:0;background-image:linear-gradient(rgba(59,130,246,0.04) 1px,transparent 1px),linear-gradient(90deg,rgba(59,130,246,0.04) 1px,transparent 1px);background-size:44px 44px;z-index:0}
.orb{position:fixed;border-radius:50%;filter:blur(90px);z-index:0;animation:fl 9s ease-in-out infinite}
.o1{width:380px;height:380px;background:rgba(59,130,246,0.07);top:-100px;right:-80px}
.o2{width:280px;height:280px;background:rgba(16,185,129,0.04);bottom:-60px;left:-60px;animation-delay:4s}
@keyframes fl{0%,100%{transform:translateY(0)}50%{transform:translateY(-18px)}}
.wrap{position:relative;z-index:10;width:100%;max-width:400px}
.card{background:var(--card);border:1px solid var(--border);border-radius:20px;padding:38px 34px 34px;backdrop-filter:blur(24px);box-shadow:0 0 80px rgba(59,130,246,0.07),0 20px 60px rgba(0,0,0,.5)}
.brand{display:flex;align-items:center;gap:14px;margin-bottom:28px}
.brand-img{width:48px;height:48px;border-radius:50%;overflow:hidden;border:1px solid var(--border);box-shadow:0 0 20px rgba(139,92,246,0.35),0 0 12px rgba(59,130,246,0.3);flex-shrink:0}
.brand-img img{width:100%;height:100%;object-fit:cover}
.brand-name{font-size:16px;font-weight:700;color:var(--text)}
.brand-sub{font-size:11px;color:var(--dim);margin-top:2px}
h1{font-size:21px;font-weight:700;color:var(--text);margin-bottom:5px;letter-spacing:-.02em}
.sub{font-size:12px;color:var(--mid);margin-bottom:24px;line-height:1.6}
.hint{display:flex;align-items:center;gap:10px;background:rgba(59,130,246,0.07);border:1px solid rgba(59,130,246,0.15);border-radius:10px;padding:10px 14px;margin-bottom:20px}
.hint-label{font-size:11px;color:var(--dim);flex:1}
.hint-val{font-family:ui-monospace,monospace;font-size:14px;font-weight:700;color:var(--accent);background:rgba(59,130,246,0.1);border:1px solid rgba(59,130,246,0.25);padding:3px 11px;border-radius:7px;cursor:pointer;transition:.15s;letter-spacing:.08em}
.hint-val:hover{background:rgba(59,130,246,0.22)}
.field{margin-bottom:18px}
.field label{display:block;font-size:10.5px;font-weight:600;color:var(--mid);margin-bottom:7px;text-transform:uppercase;letter-spacing:.06em}
.inp-wrap{position:relative}
input[type=password]{width:100%;padding:13px 44px 13px 16px;border-radius:11px;border:1px solid var(--border);background:rgba(0,0,0,.3);color:var(--text);font-family:inherit;font-size:14px;outline:none;transition:.2s}
input[type=password]:focus{border-color:rgba(59,130,246,.55);background:rgba(0,0,0,.4);box-shadow:0 0 0 3px rgba(59,130,246,.1)}
.ic{position:absolute;left:14px;top:50%;transform:translateY(-50%);color:var(--dim);font-size:18px;pointer-events:none;transition:.2s}
input:focus+.ic{color:var(--accent)}
.err{display:none;background:rgba(239,68,68,.08);border:1px solid rgba(239,68,68,.2);border-radius:10px;padding:10px 14px;margin-bottom:14px;font-size:12px;color:#F87171;align-items:center;gap:8px}
.err.show{display:flex}
.btn{width:100%;padding:13px;border-radius:11px;border:none;cursor:pointer;background:linear-gradient(135deg,#2F8FFF,#8B5CF6);color:#fff;font-family:inherit;font-size:14px;font-weight:600;display:flex;align-items:center;justify-content:center;gap:8px;box-shadow:0 4px 20px rgba(139,92,246,.35);transition:.2s;position:relative;overflow:hidden}
.btn::before{content:'';position:absolute;inset:0;background:rgba(255,255,255,.08);opacity:0;transition:.2s}
.btn:hover::before{opacity:1}
.btn:disabled{opacity:.5;cursor:not-allowed}
.footer{margin-top:22px;padding-top:18px;border-top:1px solid var(--border);display:flex;align-items:center;justify-content:center;gap:8px;font-size:11px;color:var(--dim)}
.footer a{color:var(--accent);font-weight:600;text-decoration:none;display:flex;align-items:center;gap:4px}
@keyframes spin{to{transform:rotate(360deg)}}
</style>
</head>
<body>
<div class="bg"></div><div class="grid"></div>
<div class="orb o1"></div><div class="orb o2"></div>
<div class="wrap">
  <div class="card">
    <div class="brand">
      <div class="brand-img"><img src="data:image/png;base64,__LOGO_B64__" alt="Edge"></div>
      <div><div class="brand-name">Edge Panel</div><div class="brand-sub">v11</div></div>
    </div>
    <h1>ورود به پنل</h1>
    <p class="sub">رمز عبور را برای دسترسی به داشبورد وارد کنید</p>
    <div class="err" id="err"><i class="ti ti-alert-circle"></i><span id="err-text"></span></div>
    <form id="form">
      <div class="field">
        <label>رمز عبور</label>
        <div class="inp-wrap">
          <input type="password" id="pw" placeholder="رمز عبور را وارد کنید" autofocus required>
          <i class="ti ti-lock ic"></i>
        </div>
      </div>
      <button class="btn" type="submit" id="btn"><i class="ti ti-login-2"></i> ورود به داشبورد</button>
    </form>
    <div class="footer"></div>
  </div>
</div>
<script>
document.getElementById('form').addEventListener('submit',async e=>{
  e.preventDefault();
  const btn=document.getElementById('btn'),err=document.getElementById('err'),et=document.getElementById('err-text');
  err.classList.remove('show');btn.disabled=true;
  btn.innerHTML='<i class="ti ti-loader-2" style="animation:spin 1s linear infinite"></i> در حال ورود...';
  try{
    const r=await fetch('/api/session',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({password:document.getElementById('pw').value})});
    if(!r.ok){const d=await r.json().catch(()=>({}));throw new Error(d.detail||'خطا');}
    location.href='__PANEL_PATH__';
  }catch(e){
    et.textContent=e.message;err.classList.add('show');
    btn.disabled=false;btn.innerHTML='<i class="ti ti-login-2"></i> ورود به داشبورد';
  }
});
</script>
</body></html>"""


DASHBOARD_HTML = r"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="icon" type="image/png" href="data:image/png;base64,__LOGO_B64__">
<title>Edge Panel</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@tabler/icons-webfont@3.19.0/dist/tabler-icons.min.css">
<script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/4.4.1/chart.umd.js"></script>
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{
  --bg:#060f1d;--bg2:#0a1628;--bg3:#0e1e35;
  --card:#0d1b2e;--card-b:rgba(59,130,246,0.13);--card-bh:rgba(59,130,246,0.28);
  --accent:#3B82F6;--accent2:#60A5FA;--accent-d:rgba(59,130,246,0.12);
  --green:#10B981;--green-bg:rgba(16,185,129,0.1);--green-t:#34D399;
  --red:#EF4444;--red-bg:rgba(239,68,68,0.1);--red-t:#F87171;
  --amber:#F59E0B;--amber-bg:rgba(245,158,11,0.1);--amber-t:#FCD34D;
  --purple:#8B5CF6;--purple-bg:rgba(139,92,246,0.1);
  --t1:#E8F4FF;--t2:#7BAED4;--t3:#3D6B8E;
  --sidebar-w:248px;--radius:16px;
  --shadow:0 4px 24px rgba(0,0,0,0.35);
}
[data-theme="light"]{
  --bg:#F0F4FA;--bg2:#E4EDF9;--bg3:#D5E3F5;
  --card:#FFFFFF;--card-b:rgba(59,130,246,0.15);--card-bh:rgba(59,130,246,0.35);
  --accent:#2563EB;--accent2:#1D4ED8;--accent-d:rgba(37,99,235,0.08);
  --green:#059669;--green-bg:rgba(5,150,105,0.08);--green-t:#065F46;
  --red:#DC2626;--red-bg:rgba(220,38,38,0.08);--red-t:#991B1B;
  --amber:#D97706;--amber-bg:rgba(217,119,6,0.08);--amber-t:#92400E;
  --purple:#7C3AED;--purple-bg:rgba(124,58,237,0.08);
  --t1:#0F172A;--t2:#334155;--t3:#64748B;
  --shadow:0 4px 20px rgba(0,0,0,0.1);
}
html,body{height:100%}
body{font-family:'Vazirmatn',sans-serif;background:var(--bg);color:var(--t1);min-height:100vh;display:flex;font-size:14px;transition:background .3s,color .3s}
::-webkit-scrollbar{width:5px;height:5px}
::-webkit-scrollbar-track{background:var(--bg)}
::-webkit-scrollbar-thumb{background:var(--bg3);border-radius:3px}
a{color:inherit;text-decoration:none}
.sidebar{width:var(--sidebar-w);min-height:100vh;background:var(--bg2);border-left:1px solid var(--card-b);display:flex;flex-direction:column;flex-shrink:0;position:fixed;right:0;top:0;bottom:0;z-index:200;transition:transform .25s cubic-bezier(.4,0,.2,1),background .3s,border-color .3s}
.logo{display:flex;align-items:center;gap:12px;padding:20px 16px 16px;border-bottom:1px solid var(--card-b)}
.logo-img{width:38px;height:38px;border-radius:50%;overflow:hidden;border:1px solid var(--card-b);box-shadow:0 0 14px rgba(139,92,246,.3),0 0 8px rgba(59,130,246,.25);flex-shrink:0}
.logo-img img{width:100%;height:100%;object-fit:cover}
.logo-name{font-size:13.5px;font-weight:700;color:var(--t1)}
.logo-sub{font-size:10px;color:var(--t3);margin-top:1px}
.sb-close{display:none;position:absolute;left:12px;top:20px;background:var(--accent-d);border:1px solid var(--card-b);color:var(--t2);width:30px;height:30px;border-radius:8px;font-size:16px;align-items:center;justify-content:center;cursor:pointer}
.nav-wrap{flex:1;overflow-y:auto;padding:6px 0 8px}
.nav-sec{padding:14px 14px 4px;font-size:9px;letter-spacing:.14em;text-transform:uppercase;color:var(--t3);font-weight:700}
.nav-it{display:flex;align-items:center;gap:9px;padding:9px 14px;color:var(--t3);font-size:12.5px;cursor:pointer;border-right:2px solid transparent;transition:all .15s;margin:1px 6px}
.nav-it i{font-size:16px;width:18px;text-align:center;flex-shrink:0}
.nav-it:hover{background:var(--accent-d);color:var(--t2)}
.nav-it.on{background:var(--accent-d);color:var(--t1);border-right-color:var(--accent);font-weight:600}
.nav-badge{margin-right:auto;background:rgba(59,130,246,0.15);color:var(--accent2);font-size:9px;padding:1px 6px;border-radius:20px;font-weight:700}
.sb-foot{padding:12px 14px;border-top:1px solid var(--card-b)}
.tg-btn{display:flex;align-items:center;justify-content:center;gap:8px;background:linear-gradient(135deg,#0098e6,#0077bb);color:#fff;border-radius:9px;padding:10px;font-size:12.5px;font-weight:600;font-family:inherit;border:none;cursor:pointer;width:100%;transition:.15s}
.tg-btn:hover{filter:brightness(1.1)}
.theme-btn{display:flex;align-items:center;justify-content:center;gap:7px;background:var(--accent-d);color:var(--t2);border-radius:9px;padding:8px;font-size:12px;font-weight:500;font-family:inherit;border:1px solid var(--card-b);cursor:pointer;width:100%;transition:.15s;margin-bottom:7px}
.theme-btn:hover{background:var(--card-b);color:var(--t1)}
.logout-btn{display:flex;align-items:center;justify-content:center;gap:7px;background:var(--red-bg);color:var(--red-t);border-radius:9px;padding:8px;font-size:12px;font-weight:500;font-family:inherit;border:1px solid rgba(239,68,68,0.2);cursor:pointer;width:100%;transition:.15s;margin-top:6px}
.logout-btn:hover{background:rgba(239,68,68,0.2)}
.mob-top{display:none;position:fixed;top:0;right:0;left:0;height:52px;background:var(--bg2);border-bottom:1px solid var(--card-b);z-index:150;align-items:center;justify-content:space-between;padding:0 14px;transition:background .3s}
.mob-top .ml{display:flex;align-items:center;gap:9px}
.mob-logo{width:28px;height:28px;border-radius:50%;overflow:hidden;box-shadow:0 0 8px rgba(139,92,246,.35)}
.mob-logo img{width:100%;height:100%;object-fit:cover}
.mob-title{color:var(--t1);font-size:13px;font-weight:700}
.mob-right{display:flex;gap:6px}
.menu-btn,.theme-mob{background:var(--accent-d);border:1px solid var(--card-b);color:var(--t2);width:34px;height:34px;border-radius:8px;font-size:17px;display:flex;align-items:center;justify-content:center;cursor:pointer;transition:.15s}
.overlay{display:none;position:fixed;inset:0;background:rgba(0,0,0,.55);z-index:190;backdrop-filter:blur(3px)}
.overlay.show{display:block}
.main{margin-right:var(--sidebar-w);flex:1;padding:28px 28px 60px;min-width:0;transition:margin .25s}
.pg{display:none}
.pg.on{display:block;animation:fi .2s ease}
@keyframes fi{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.topbar{display:flex;align-items:flex-start;justify-content:space-between;margin-bottom:22px;flex-wrap:wrap;gap:12px}
.tb-title{font-size:18px;font-weight:700;color:var(--t1);display:flex;align-items:center;gap:8px;letter-spacing:-.02em}
.tb-title i{color:var(--accent);font-size:20px}
.tb-sub{font-size:11px;color:var(--t3);margin-top:4px}
.tb-right{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.badge{font-size:10px;padding:3px 10px;border-radius:20px;font-weight:700;display:inline-flex;align-items:center;gap:5px;white-space:nowrap}
.bg-green{background:var(--green-bg);color:var(--green-t)}
.bg-blue{background:var(--accent-d);color:var(--accent2)}
.bg-amber{background:var(--amber-bg);color:var(--amber-t)}
.bg-red{background:var(--red-bg);color:var(--red-t)}
.bg-purple{background:var(--purple-bg);color:#A78BFA}
.dot{width:6px;height:6px;border-radius:50%;flex-shrink:0;display:inline-block}
.dg{background:var(--green)}.dr{background:var(--red)}.da{background:var(--amber)}.db{background:var(--accent)}
.pulse{animation:pulse 2s infinite}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.25}}
.metrics{display:grid;grid-template-columns:repeat(4,1fr);gap:13px;margin-bottom:18px}
.metric{background:var(--card);border:1px solid var(--card-b);border-radius:var(--radius);padding:17px 17px 14px;transition:all .2s;position:relative;overflow:hidden;cursor:default}
.metric::after{content:'';position:absolute;top:0;right:0;width:3px;height:100%;background:var(--accent);opacity:0;transition:.2s}
.metric:hover{border-color:var(--card-bh);transform:translateY(-2px);box-shadow:var(--shadow)}
.metric:hover::after{opacity:1}
.metric.suc::after{background:var(--green)}
.metric.dan::after{background:var(--red)}
/* ══════ صفحه ترافیک - ریدیزاین ══════ */
.traf-hero{display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr;gap:13px;margin-bottom:18px}
.traf-main-stat{background:linear-gradient(155deg,var(--bg3) 0%,var(--card) 60%);border:1px solid var(--card-b);border-radius:20px;padding:22px 24px;position:relative;overflow:hidden}
.traf-main-stat::before{content:'';position:absolute;top:-50px;left:-50px;width:200px;height:200px;background:radial-gradient(circle,var(--accent-d),transparent 70%);pointer-events:none}
.traf-main-label{font-size:10.5px;color:var(--t3);font-weight:700;text-transform:uppercase;letter-spacing:.08em;display:flex;align-items:center;gap:6px;margin-bottom:10px;position:relative;z-index:1}
.traf-main-val{font-size:34px;font-weight:800;color:var(--t1);line-height:1;letter-spacing:-.02em;display:flex;align-items:baseline;gap:6px;position:relative;z-index:1}
.traf-main-val span{font-size:14px;font-weight:500;color:var(--t3)}
.traf-trend{display:inline-flex;align-items:center;gap:4px;font-size:11px;font-weight:700;padding:4px 10px;border-radius:20px;margin-top:12px;position:relative;z-index:1}
.traf-trend.up{background:var(--green-bg);color:var(--green-t)}
.traf-trend.down{background:var(--red-bg);color:var(--red-t)}
.traf-mini{background:var(--card);border:1px solid var(--card-b);border-radius:20px;padding:18px 19px;display:flex;flex-direction:column;justify-content:space-between;transition:.2s}
.traf-mini:hover{border-color:var(--card-bh);transform:translateY(-2px)}
.traf-mini-top{display:flex;align-items:center;justify-content:space-between;margin-bottom:14px}
.traf-mini-icon{width:32px;height:32px;border-radius:9px;background:var(--accent-d);color:var(--accent);display:flex;align-items:center;justify-content:center;font-size:15px}
.traf-mini-icon.pk{background:var(--amber-bg);color:var(--amber)}
.traf-mini-icon.lo{background:var(--purple-bg);color:var(--purple)}
.traf-mini-label{font-size:9.5px;color:var(--t3);font-weight:700;text-transform:uppercase;letter-spacing:.06em}
.traf-mini-val{font-size:21px;font-weight:800;color:var(--t1);letter-spacing:-.01em}
.traf-mini-sub{font-size:9.5px;color:var(--t3);margin-top:3px}

.traf-chart-card{background:var(--card);border:1px solid var(--card-b);border-radius:22px;padding:22px 24px 18px;box-shadow:var(--shadow);margin-bottom:16px}
.traf-chart-head{display:flex;align-items:center;justify-content:space-between;margin-bottom:6px;flex-wrap:wrap;gap:10px}
.traf-chart-title{font-size:14px;font-weight:800;color:var(--t1);display:flex;align-items:center;gap:8px}
.traf-chart-title i{color:var(--accent);font-size:18px}
.traf-chart-sub{font-size:10.5px;color:var(--t3);margin-top:3px}
.traf-legend{display:flex;gap:14px;align-items:center}
.traf-legend-item{display:flex;align-items:center;gap:6px;font-size:10.5px;color:var(--t2);font-weight:600}
.traf-legend-dot{width:8px;height:8px;border-radius:3px}
.traf-range-tabs{display:flex;gap:4px;background:var(--accent-d);padding:3px;border-radius:10px;border:1px solid var(--card-b)}
.traf-range-tab{padding:6px 13px;border-radius:8px;font-size:10.5px;font-weight:700;color:var(--t3);cursor:pointer;transition:.15s;border:none;background:transparent;font-family:inherit}
.traf-range-tab.on{background:var(--accent);color:#fff;box-shadow:0 2px 8px rgba(59,130,246,.35)}
.traf-chart-body{height:320px;margin-top:14px;position:relative}

@media(max-width:900px){.traf-hero{grid-template-columns:1fr 1fr}}
@media(max-width:520px){.traf-hero{grid-template-columns:1fr}.traf-chart-body{height:260px}}
.m-icon{width:34px;height:34px;border-radius:8px;background:var(--accent-d);display:flex;align-items:center;justify-content:center;margin-bottom:11px;color:var(--accent);font-size:17px}
.m-icon.suc{background:var(--green-bg);color:var(--green)}
.m-icon.dan{background:var(--red-bg);color:var(--red)}
.m-icon.pur{background:var(--purple-bg);color:var(--purple)}
.m-label{font-size:10px;color:var(--t3);margin-bottom:4px;font-weight:600;text-transform:uppercase;letter-spacing:.05em}
.m-val{font-size:25px;font-weight:700;color:var(--t1);line-height:1;letter-spacing:-.02em}
.m-unit{font-size:12px;font-weight:400;color:var(--t3)}
.m-sub{font-size:10px;color:var(--t3);margin-top:6px;display:flex;align-items:center;gap:3px}
.edge-box{background:linear-gradient(135deg,var(--bg3) 0%,var(--bg2) 100%);border:1px solid var(--card-b);border-radius:18px;padding:20px 22px;margin-bottom:18px;box-shadow:var(--shadow);position:relative;overflow:hidden;transition:background .3s}
.edge-box::before{content:'';position:absolute;top:-50px;left:-50px;width:180px;height:180px;background:radial-gradient(circle,var(--accent-d),transparent 70%);pointer-events:none}
.vl-header{display:flex;align-items:center;justify-content:space-between;margin-bottom:13px;flex-wrap:wrap;gap:8px}
.vl-title{color:var(--t2);font-size:11px;display:flex;align-items:center;gap:6px;font-weight:700;text-transform:uppercase;letter-spacing:.06em}
.vl-title i{color:var(--accent);font-size:15px}
.vl-code{background:rgba(0,0,0,.18);border:1px solid var(--card-b);border-radius:9px;padding:13px 15px;font-size:11px;font-family:ui-monospace,monospace;color:var(--accent2);word-break:break-all;line-height:1.8;letter-spacing:.01em}
[data-theme="light"] .vl-code{background:rgba(0,0,0,.04)}
.vl-actions{display:flex;gap:8px;margin-top:13px;flex-wrap:wrap}
.btn{font-family:inherit;font-size:12px;font-weight:500;border-radius:9px;padding:8px 14px;cursor:pointer;display:inline-flex;align-items:center;gap:5px;border:none;transition:all .15s;white-space:nowrap}
.btn i{font-size:13px}
.btn:disabled{opacity:.4;cursor:not-allowed}
.btn-p{background:linear-gradient(135deg,#2F8FFF,#8B5CF6);color:#fff;box-shadow:0 2px 14px rgba(139,92,246,.35)}
.btn-p:hover{background:#2563EB;box-shadow:0 4px 18px rgba(59,130,246,.4)}
.btn-o{background:transparent;border:1px solid var(--card-b);color:var(--t2)}
.btn-o:hover{background:var(--accent-d);border-color:rgba(59,130,246,.3)}
.btn-g{background:var(--accent-d);color:var(--accent2);border:1px solid rgba(59,130,246,.15)}
.btn-g:hover{background:rgba(59,130,246,.22)}
.btn-d{background:var(--red-bg);color:var(--red-t);border:1px solid rgba(239,68,68,.2)}
.btn-d:hover{background:rgba(239,68,68,.2)}
.btn-pur{background:var(--purple-bg);color:#A78BFA;border:1px solid rgba(139,92,246,.2)}
.btn-pur:hover{background:rgba(139,92,246,.22)}
.btn-amber{background:var(--amber-bg);color:var(--amber-t);border:1px solid rgba(245,158,11,.2)}
.btn-amber:hover{background:rgba(245,158,11,.22)}
.btn-sm{padding:5px 9px;font-size:10.5px;border-radius:7px}
.btn-icon{width:30px;height:30px;padding:0;justify-content:center;border-radius:5px}
.card{background:var(--card);border:1px solid var(--card-b);border-radius:var(--radius);padding:18px 20px;transition:border-color .2s,background .3s}
.card:hover{border-color:var(--card-bh)}
.card-title{font-size:12.5px;font-weight:700;color:var(--t1);margin-bottom:15px;display:flex;align-items:center;gap:7px}
.card-title i{font-size:16px;color:var(--accent)}
.ml-auto{margin-right:auto}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:13px;margin-bottom:16px}
.g3{display:grid;grid-template-columns:2fr 1fr;gap:13px;margin-bottom:16px}
.mb16{margin-bottom:16px}
.sr{display:flex;align-items:center;justify-content:space-between;padding:9px 0;border-bottom:1px solid rgba(59,130,246,0.05);font-size:12px}
.sr:last-child{border-bottom:none}
.sr-k{color:var(--t2);display:flex;align-items:center;gap:6px}
.sr-k i{font-size:13px;color:var(--t3)}
.sr-v{color:var(--t1);font-weight:600;font-size:11.5px}
.ch{position:relative;height:230px}
.ch-lg{position:relative;height:330px}
.ch-sm{position:relative;height:185px}
.exp-chip{font-size:9px;padding:3px 8px;border-radius:6px;font-weight:700;display:inline-flex;align-items:center;gap:3px}
.ec-ok{background:var(--green-bg);color:var(--green-t)}
.ec-warn{background:var(--amber-bg);color:var(--amber-t)}
.ec-exp{background:var(--red-bg);color:var(--red-t)}
.ec-inf{background:var(--accent-d);color:var(--accent2)}
.tog{width:19px;height:34px;border-radius:19px;background:rgba(100,116,139,0.25);position:relative;cursor:pointer;transition:.2s;flex-shrink:0;border:none}
.tog::after{content:'';position:absolute;width:13px;height:13px;border-radius:50%;background:#fff;left:3px;bottom:3px;transition:.2s;box-shadow:0 1px 3px rgba(0,0,0,.3)}
.tog.on{background:var(--green)}
.tog.on::after{bottom:18px}
.form-row{display:flex;gap:9px;flex-wrap:wrap;align-items:flex-end}
.fg{display:flex;flex-direction:column;gap:5px}
.fg label{font-size:10px;color:var(--t3);font-weight:700;text-transform:uppercase;letter-spacing:.06em}
.fi,.fs{padding:9px 12px;border-radius:9px;border:1px solid var(--card-b);background:rgba(0,0,0,.18);color:var(--t1);font-family:inherit;font-size:12px;outline:none;transition:.15s;min-width:100px}
[data-theme="light"] .fi,[data-theme="light"] .fs{background:rgba(0,0,0,.04)}
.fi::placeholder{color:var(--t3)}
.fi:focus,.fs:focus{border-color:rgba(59,130,246,.45);background:rgba(0,0,0,.25);box-shadow:0 0 0 3px rgba(59,130,246,.08)}
.fs option{background:var(--bg2)}
[data-theme="light"] .fs option{background:#fff}
.cl{background:var(--accent-d);border:1px solid rgba(59,130,246,.15);border-radius:10px;padding:11px 13px;font-size:11px;color:var(--t2);display:flex;gap:9px;align-items:flex-start;line-height:1.8;margin-top:12px}
.cl i{font-size:15px;color:var(--accent);margin-top:1px;flex-shrink:0}
.cl.amber{background:var(--amber-bg);border-color:rgba(245,158,11,.2);color:var(--amber-t)}
/* ══════ پنل ساخت کانال - طراحی جدید ══════ */
.create-panel{background:linear-gradient(155deg,var(--bg3) 0%,var(--card) 55%);border:1px solid var(--card-b);border-radius:22px;padding:0;overflow:hidden;box-shadow:var(--shadow);margin-bottom:16px;position:relative}
.create-panel::before{content:'';position:absolute;top:-60px;left:-60px;width:220px;height:220px;background:radial-gradient(circle,var(--accent-d),transparent 70%);pointer-events:none}
.cp-head{display:flex;align-items:center;gap:13px;padding:22px 24px 18px;position:relative;z-index:1}
.cp-head-icon{width:44px;height:44px;border-radius:13px;background:linear-gradient(135deg,var(--accent),var(--accent2));display:flex;align-items:center;justify-content:center;color:#fff;font-size:20px;flex-shrink:0;box-shadow:0 6px 18px rgba(59,130,246,.35)}
.cp-head-text{flex:1;min-width:0}
.cp-head-title{font-size:15px;font-weight:800;color:var(--t1);letter-spacing:-.01em}
.cp-head-sub{font-size:11px;color:var(--t3);margin-top:2px}
.cp-body{padding:2px 24px 22px;position:relative;z-index:1}
.cp-row{display:grid;grid-template-columns:1.3fr 1fr;gap:14px;margin-bottom:16px}
.cp-block{background:rgba(0,0,0,.14);border:1px solid var(--card-b);border-radius:14px;padding:14px 16px}
[data-theme="light"] .cp-block{background:rgba(37,99,235,.03)}
.cp-block-label{font-size:10px;font-weight:800;color:var(--t2);text-transform:uppercase;letter-spacing:.08em;display:flex;align-items:center;gap:6px;margin-bottom:11px}
.cp-block-label i{color:var(--accent);font-size:14px}
.cp-input-full{width:100%;padding:10px 13px;border-radius:10px;border:1px solid var(--card-b);background:rgba(0,0,0,.18);color:var(--t1);font-family:inherit;font-size:12.5px;outline:none;transition:.15s}
[data-theme="light"] .cp-input-full{background:#fff}
.cp-input-full:focus{border-color:rgba(59,130,246,.5);box-shadow:0 0 0 3px rgba(59,130,246,.1)}
.cp-input-full::placeholder{color:var(--t3)}
.cp-mini-row{display:flex;gap:8px;margin-top:9px}
.cp-quota-inputs{display:flex;gap:8px}
.cp-quota-inputs .cp-input-full{flex:1}
.cp-quota-inputs select.cp-input-full{flex:0 0 76px}
.chip-row{display:flex;gap:6px;flex-wrap:wrap;margin-top:9px}
.chip{font-size:10.5px;font-weight:700;padding:5px 12px;border-radius:8px;background:var(--accent-d);color:var(--t2);border:1px solid var(--card-b);cursor:pointer;transition:.15s;white-space:nowrap}
.chip:hover{background:rgba(59,130,246,.18);color:var(--accent2)}
.chip.active{background:var(--accent);color:#fff;border-color:var(--accent);box-shadow:0 3px 10px rgba(59,130,246,.35)}
.proto-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:9px}
.proto-card{border:1.5px solid var(--card-b);border-radius:13px;padding:13px 12px;cursor:pointer;transition:.18s;text-align:center;position:relative;background:rgba(0,0,0,.1)}
[data-theme="light"] .proto-card{background:#fff}
.proto-card:hover{border-color:var(--card-bh);transform:translateY(-1px)}
.proto-card.active{border-color:var(--accent);background:var(--accent-d);box-shadow:0 0 0 3px rgba(59,130,246,.1)}
.proto-card.active .proto-card-check{opacity:1;transform:scale(1)}
.proto-card-check{position:absolute;top:7px;left:7px;width:16px;height:16px;border-radius:50%;background:var(--accent);color:#fff;font-size:10px;display:flex;align-items:center;justify-content:center;opacity:0;transform:scale(.5);transition:.18s}
.proto-card-icon{width:32px;height:32px;border-radius:9px;background:var(--accent-d);color:var(--accent);display:flex;align-items:center;justify-content:center;font-size:16px;margin:0 auto 8px}
.proto-card.active .proto-card-icon{background:var(--accent);color:#fff}
.proto-card-title{font-size:11px;font-weight:800;color:var(--t1)}
.proto-card-desc{font-size:9px;color:var(--t3);margin-top:3px;line-height:1.5}
.cp-footer{display:flex;align-items:center;justify-content:space-between;gap:12px;padding-top:16px;border-top:1px solid var(--card-b);flex-wrap:wrap}
.cp-footer-note{display:flex;align-items:center;gap:8px;font-size:10.5px;color:var(--t3);line-height:1.7;flex:1;min-width:220px}
.cp-footer-note i{color:var(--accent);font-size:15px;flex-shrink:0}
.cp-submit-btn{background:linear-gradient(135deg,var(--accent),var(--accent2));color:#fff;border:none;border-radius:13px;padding:13px 26px;font-family:inherit;font-size:13px;font-weight:800;cursor:pointer;display:flex;align-items:center;gap:8px;box-shadow:0 6px 20px rgba(59,130,246,.35);transition:.18s;white-space:nowrap}
.cp-submit-btn:hover{transform:translateY(-2px);box-shadow:0 10px 26px rgba(59,130,246,.45)}
.cp-submit-btn:active{transform:translateY(0) scale(.98)}
@media(max-width:760px){
  .cp-row{grid-template-columns:1fr}
  .proto-cards{grid-template-columns:1fr}
  .cp-footer{flex-direction:column;align-items:stretch}
  .cp-submit-btn{justify-content:center}
}
/* ══════ پنل اطلاعات سرور ══════ */
.srv-panel{background:linear-gradient(155deg,var(--bg3) 0%,var(--card) 60%);border:1px solid var(--card-b);border-radius:22px;overflow:hidden;box-shadow:var(--shadow);position:relative}
.srv-panel::before{content:'';position:absolute;top:-60px;left:-60px;width:200px;height:200px;background:radial-gradient(circle,var(--accent-d),transparent 70%);pointer-events:none}
.srv-hero{display:flex;align-items:center;gap:14px;padding:22px 24px;position:relative;z-index:1;border-bottom:1px solid var(--card-b)}
.srv-hero-icon{width:50px;height:50px;border-radius:14px;background:linear-gradient(135deg,var(--accent),var(--accent2));display:flex;align-items:center;justify-content:center;color:#fff;font-size:22px;flex-shrink:0;box-shadow:0 6px 18px rgba(59,130,246,.35)}
.srv-hero-text{flex:1;min-width:0}
.srv-hero-domain{font-size:15px;font-weight:800;color:var(--t1);word-break:break-all}
.srv-hero-sub{font-size:10.5px;color:var(--t3);margin-top:4px;display:flex;align-items:center;gap:6px}
.srv-tiles{display:grid;grid-template-columns:1fr 1fr;gap:11px;padding:20px 22px 22px;position:relative;z-index:1}
.srv-tile{display:flex;align-items:center;gap:11px;background:rgba(0,0,0,.14);border:1px solid var(--card-b);border-radius:13px;padding:12px 14px;transition:.18s}
[data-theme="light"] .srv-tile{background:rgba(37,99,235,.03)}
.srv-tile:hover{border-color:var(--card-bh);transform:translateY(-1px)}
.srv-tile-icon{width:34px;height:34px;border-radius:10px;background:var(--accent-d);color:var(--accent);display:flex;align-items:center;justify-content:center;font-size:16px;flex-shrink:0}
.srv-tile-text{min-width:0}
.srv-tile-label{font-size:9.5px;color:var(--t3);font-weight:700;text-transform:uppercase;letter-spacing:.05em;margin-bottom:3px}
.srv-tile-val{font-size:12px;font-weight:700;color:var(--t1);word-break:break-word}

/* ══════ پنل تغییر رمز ══════ */
.pw-panel{background:linear-gradient(155deg,var(--bg3) 0%,var(--card) 60%);border:1px solid var(--card-b);border-radius:22px;overflow:hidden;box-shadow:var(--shadow);position:relative}
.pw-panel::before{content:'';position:absolute;top:-60px;right:-60px;width:200px;height:200px;background:radial-gradient(circle,var(--purple-bg),transparent 70%);pointer-events:none}
.pw-hero{display:flex;align-items:center;gap:14px;padding:22px 24px 18px;position:relative;z-index:1}
.pw-hero-icon{width:50px;height:50px;border-radius:14px;background:linear-gradient(135deg,var(--purple),#6D48D6);display:flex;align-items:center;justify-content:center;color:#fff;font-size:22px;flex-shrink:0;box-shadow:0 6px 18px rgba(139,92,246,.35)}
.pw-hero-text{flex:1;min-width:0}
.pw-hero-title{font-size:15px;font-weight:800;color:var(--t1)}
.pw-hero-sub{font-size:10.5px;color:var(--t3);margin-top:3px}
.pw-body{padding:2px 24px 22px;position:relative;z-index:1}
.pw-field{position:relative;margin-bottom:13px}
.pw-field label{display:block;font-size:10px;font-weight:700;color:var(--t2);text-transform:uppercase;letter-spacing:.06em;margin-bottom:7px}
.pw-input{width:100%;padding:11px 42px 11px 14px;border-radius:11px;border:1px solid var(--card-b);background:rgba(0,0,0,.18);color:var(--t1);font-family:inherit;font-size:12.5px;outline:none;transition:.15s}
[data-theme="light"] .pw-input{background:#fff}
.pw-input:focus{border-color:rgba(139,92,246,.5);box-shadow:0 0 0 3px rgba(139,92,246,.1)}
.pw-eye{position:absolute;left:12px;top:34px;background:none;border:none;color:var(--t3);cursor:pointer;font-size:16px;padding:4px;display:flex}
.pw-eye:hover{color:var(--purple)}
.pw-strength{height:4px;border-radius:3px;background:var(--accent-d);margin-top:8px;overflow:hidden;display:flex;gap:3px}
.pw-strength-seg{flex:1;height:100%;border-radius:3px;background:rgba(100,116,139,.2);transition:.25s}
.pw-strength-label{font-size:9.5px;color:var(--t3);margin-top:5px;display:flex;align-items:center;gap:5px}
.pw-reqs{display:flex;flex-wrap:wrap;gap:6px;margin-top:11px;margin-bottom:16px}
.pw-req{font-size:9.5px;padding:4px 10px;border-radius:7px;background:var(--accent-d);color:var(--t3);font-weight:600;display:flex;align-items:center;gap:4px;transition:.18s}
.pw-req.met{background:var(--green-bg);color:var(--green-t)}
.pw-submit{width:100%;justify-content:center;background:linear-gradient(135deg,var(--purple),#6D48D6);color:#fff;border:none;border-radius:12px;padding:12px;font-family:inherit;font-size:13px;font-weight:800;cursor:pointer;display:flex;align-items:center;gap:8px;box-shadow:0 6px 18px rgba(139,92,246,.32);transition:.18s}
.pw-submit:hover{transform:translateY(-2px);box-shadow:0 10px 24px rgba(139,92,246,.42)}
.pw-submit:active{transform:translateY(0) scale(.98)}

/* ══════ اتصالات فعال - نسخه پیشرفته ══════ */
.conn-hero{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-bottom:18px}
.conn-hero-tile{background:var(--card);border:1px solid var(--card-b);border-radius:16px;padding:16px 18px;position:relative;overflow:hidden;transition:.2s}
.conn-hero-tile:hover{border-color:var(--card-bh);transform:translateY(-2px);box-shadow:var(--shadow)}
.conn-hero-tile::after{content:'';position:absolute;bottom:0;left:0;right:0;height:2px;background:linear-gradient(90deg,var(--green),transparent)}
.conn-hero-icon{width:32px;height:32px;border-radius:9px;background:var(--green-bg);color:var(--green-t);display:flex;align-items:center;justify-content:center;font-size:15px;margin-bottom:10px}
.conn-hero-tile:nth-child(2) .conn-hero-icon{background:var(--accent-d);color:var(--accent)}
.conn-hero-tile:nth-child(3) .conn-hero-icon{background:var(--purple-bg);color:var(--purple)}
.conn-hero-tile:nth-child(4) .conn-hero-icon{background:var(--amber-bg);color:var(--amber)}
.conn-hero-label{font-size:9.5px;color:var(--t3);font-weight:700;text-transform:uppercase;letter-spacing:.06em;margin-bottom:4px}
.conn-hero-val{font-size:21px;font-weight:800;color:var(--t1);line-height:1;letter-spacing:-.02em}
.conn-hero-unit{font-size:11px;color:var(--t3);font-weight:500}

.conn-toolbar{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:14px;flex-wrap:wrap}
.conn-toolbar-title{font-size:12px;font-weight:800;color:var(--t2);display:flex;align-items:center;gap:7px;text-transform:uppercase;letter-spacing:.06em}
.conn-toolbar-title i{color:var(--green);font-size:15px}
.conn-live-badge{display:flex;align-items:center;gap:6px;font-size:10.5px;font-weight:700;color:var(--green-t);background:var(--green-bg);padding:5px 12px;border-radius:20px;border:1px solid rgba(16,185,129,.2)}
.conn-live-dot{width:6px;height:6px;border-radius:50%;background:var(--green);animation:pulse 1.6s infinite}

.conn-grid-v2{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px}
.conn-card-v2{background:var(--card);border:1px solid var(--card-b);border-radius:18px;padding:0;overflow:hidden;transition:all .22s cubic-bezier(.4,0,.2,1);position:relative}
.conn-card-v2:hover{border-color:var(--card-bh);transform:translateY(-3px);box-shadow:0 14px 32px rgba(0,0,0,.22)}
.conn-card-v2-glow{position:absolute;top:-40px;left:-40px;width:140px;height:140px;background:radial-gradient(circle,rgba(16,185,129,.1),transparent 70%);pointer-events:none}
.conn-card-v2-top{display:flex;align-items:center;gap:12px;padding:16px 17px 13px;position:relative;z-index:1}
.conn-avatar{width:42px;height:42px;border-radius:13px;background:linear-gradient(135deg,var(--green),#0D9668);display:flex;align-items:center;justify-content:center;color:#fff;font-size:18px;flex-shrink:0;position:relative;box-shadow:0 4px 14px rgba(16,185,129,.3)}
.conn-avatar::after{content:'';position:absolute;inset:-4px;border-radius:16px;border:1.5px solid var(--green);opacity:.4;animation:breathe2 2.4s ease-in-out infinite}
@keyframes breathe2{0%,100%{transform:scale(1);opacity:.4}50%{transform:scale(1.12);opacity:0}}
.conn-card-v2-id{flex:1;min-width:0}
.conn-ip-v2{font-family:ui-monospace,monospace;font-size:14px;font-weight:800;color:var(--t1);display:flex;align-items:center;gap:6px}
.conn-ip-copy{background:none;border:none;color:var(--t3);cursor:pointer;font-size:12px;padding:2px;display:flex;transition:.15s}
.conn-ip-copy:hover{color:var(--accent)}
.conn-label-v2{font-size:10.5px;color:var(--t3);margin-top:2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.conn-status-pill{font-size:9px;font-weight:800;padding:4px 9px;border-radius:20px;background:var(--green-bg);color:var(--green-t);display:flex;align-items:center;gap:4px;white-space:nowrap;flex-shrink:0}
.conn-card-v2-divider{height:1px;background:linear-gradient(90deg,transparent,var(--card-b) 15%,var(--card-b) 85%,transparent);margin:0 17px}
.conn-card-v2-body{padding:14px 17px 16px}
.conn-proto-row{margin-bottom:12px}
.conn-stat-row{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:12px}
.conn-stat-box{display:flex;align-items:center;gap:8px}
.conn-stat-icon{width:26px;height:26px;border-radius:8px;background:var(--accent-d);color:var(--accent);display:flex;align-items:center;justify-content:center;font-size:12px;flex-shrink:0}
.conn-stat-icon.time{background:var(--purple-bg);color:var(--purple)}
.conn-stat-text-label{font-size:8.5px;color:var(--t3);font-weight:700;text-transform:uppercase;letter-spacing:.04em}
.conn-stat-text-val{font-size:11.5px;font-weight:700;color:var(--t1);margin-top:1px}
.conn-duration-track{height:5px;border-radius:4px;background:var(--accent-d);overflow:hidden;position:relative}
.conn-duration-fill{height:100%;border-radius:4px;background:linear-gradient(90deg,var(--green),#3FD79C);position:relative;overflow:hidden}
.conn-duration-fill::after{content:'';position:absolute;inset:0;background:linear-gradient(90deg,transparent,rgba(255,255,255,.35),transparent);width:40%;animation:shimmer 1.8s linear infinite}
@keyframes shimmer{0%{transform:translateX(-120%)}100%{transform:translateX(280%)}}

.conn-empty-v2{text-align:center;padding:70px 20px;background:var(--card);border:1px dashed var(--card-b);border-radius:20px}
.conn-empty-v2-icon{width:64px;height:64px;border-radius:18px;background:var(--accent-d);display:flex;align-items:center;justify-content:center;font-size:28px;color:var(--t3);margin:0 auto 16px}
.conn-empty-v2-title{font-size:13.5px;font-weight:700;color:var(--t2);margin-bottom:5px}
.conn-empty-v2-sub{font-size:11px;color:var(--t3)}

@media(max-width:760px){.conn-hero{grid-template-columns:1fr 1fr}}
@media(max-width:500px){.conn-grid-v2{grid-template-columns:1fr}}

@media(max-width:560px){.srv-tiles{grid-template-columns:1fr}}
.cl.amber i{color:var(--amber)}
.sub-box{background:rgba(139,92,246,.07);border:1px solid rgba(139,92,246,.2);border-radius:10px;padding:14px 16px;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;margin-top:11px}
.sub-url{font-family:ui-monospace,monospace;font-size:10.5px;color:#A78BFA;word-break:break-all;flex:1}
.spbar{height:4px;border-radius:3px;background:var(--accent-d);margin-top:5px;overflow:hidden}
.spfill{height:100%;border-radius:3px;background:linear-gradient(90deg,var(--accent),var(--accent2));transition:width 1s}
.empty{text-align:center;padding:50px 20px;color:var(--t3)}
.empty i{font-size:40px;opacity:.3;margin-bottom:12px;display:block}
.empty p{font-size:12.5px;margin-top:4px}
/* ══════ گروه‌های باندل - ریدیزاین کامل ══════ */
.groups-toolbar{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:16px;flex-wrap:wrap}
.groups-search{flex:1;min-width:200px;position:relative}
.groups-search input{width:100%;padding:11px 40px 11px 15px;border-radius:12px;border:1px solid var(--card-b);background:var(--card);color:var(--t1);font-family:inherit;font-size:12.5px;outline:none;transition:.15s}
.groups-search input:focus{border-color:rgba(139,92,246,.5);box-shadow:0 0 0 3px rgba(139,92,246,.1)}
.groups-search i{position:absolute;left:14px;top:50%;transform:translateY(-50%);color:var(--t3);font-size:15px}

.sub-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:16px;margin-bottom:18px}
.sub-card{background:var(--card);border:1px solid var(--card-b);border-radius:20px;padding:0;overflow:hidden;transition:all .25s cubic-bezier(.4,0,.2,1);position:relative}
.sub-card:hover{border-color:var(--card-bh);transform:translateY(-4px);box-shadow:0 16px 36px rgba(0,0,0,.24)}
.sub-card-top{background:linear-gradient(155deg,var(--purple-bg) 0%,transparent 65%);padding:20px 20px 16px;position:relative}
.sub-card-top::before{content:'';position:absolute;top:-30px;left:-30px;width:130px;height:130px;background:radial-gradient(circle,rgba(139,92,246,.14),transparent 70%);pointer-events:none}
.sub-card-head-v2{display:flex;align-items:flex-start;gap:13px;position:relative;z-index:1}
.sub-card-icon{width:46px;height:46px;border-radius:14px;background:linear-gradient(135deg,var(--purple),#6D48D6);display:flex;align-items:center;justify-content:center;color:#fff;font-size:20px;flex-shrink:0;box-shadow:0 6px 16px rgba(139,92,246,.35)}
.sub-card-titles{flex:1;min-width:0}
.sub-card-name-v2{font-size:15.5px;font-weight:800;color:var(--t1);letter-spacing:-.01em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sub-card-desc-v2{font-size:11px;color:var(--t3);margin-top:3px;line-height:1.6;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.sub-card-lock-badge{flex-shrink:0;width:26px;height:26px;border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:12px}
.sub-card-lock-badge.locked{background:var(--amber-bg);color:var(--amber-t)}
.sub-card-lock-badge.open{background:var(--green-bg);color:var(--green-t)}

.sub-card-stats{display:grid;grid-template-columns:repeat(3,1fr);gap:0;position:relative;z-index:1;margin-top:16px;background:rgba(0,0,0,.14);border:1px solid var(--card-b);border-radius:13px;overflow:hidden}
[data-theme="light"] .sub-card-stats{background:rgba(124,58,237,.03)}
.sub-card-stat{padding:11px 8px;text-align:center;border-left:1px solid var(--card-b)}
.sub-card-stat:last-child{border-left:none}
.sub-card-stat-val{font-size:15px;font-weight:800;color:var(--t1);line-height:1.2}
.sub-card-stat-label{font-size:8.5px;color:var(--t3);font-weight:700;text-transform:uppercase;letter-spacing:.05em;margin-top:4px}

.sub-card-url-row{margin:14px 20px 0;background:rgba(139,92,246,.08);border:1px dashed rgba(139,92,246,.25);border-radius:11px;padding:9px 12px;display:flex;align-items:center;gap:8px}
.sub-card-url-text{font-family:ui-monospace,monospace;font-size:9.5px;color:#A78BFA;flex:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sub-card-url-copy{background:none;border:none;color:var(--purple);cursor:pointer;font-size:13px;padding:3px;display:flex;flex-shrink:0;transition:.15s}
.sub-card-url-copy:hover{color:#A78BFA;transform:scale(1.1)}

.sub-card-bottom{padding:14px 20px 18px;display:flex;gap:7px;flex-wrap:wrap}
.sub-card-bottom .btn{flex:1;justify-content:center;min-width:fit-content}

.groups-empty-v2{text-align:center;padding:70px 20px;background:var(--card);border:1px dashed var(--card-b);border-radius:20px;grid-column:1/-1}
.groups-empty-v2-icon{width:64px;height:64px;border-radius:18px;background:var(--purple-bg);display:flex;align-items:center;justify-content:center;font-size:28px;color:var(--purple);margin:0 auto 16px}
.groups-empty-v2-title{font-size:13.5px;font-weight:700;color:var(--t2);margin-bottom:5px}
.groups-empty-v2-sub{font-size:11px;color:var(--t3)}

/* ══════ مودال ساخت گروه - نسخه فشرده ══════ */
.modal-v2{background:var(--card);border:1px solid var(--card-b);border-radius:22px;padding:0;max-width:430px;width:calc(100% - 32px);max-height:92vh;overflow-y:auto;position:relative;animation:fi .2s ease;box-shadow:0 24px 70px rgba(0,0,0,.5)}
.modal-v2-head{background:linear-gradient(155deg,rgba(139,92,246,.14) 0%,transparent 65%);padding:18px 22px 14px;position:relative;overflow:hidden}
.modal-v2-head::before{content:'';position:absolute;top:-50px;left:-50px;width:160px;height:160px;background:radial-gradient(circle,rgba(139,92,246,.2),transparent 70%);pointer-events:none}
.modal-v2-close{position:absolute;top:14px;left:14px;background:var(--accent-d);border:1px solid var(--card-b);color:var(--t2);width:30px;height:30px;border-radius:9px;font-size:15px;display:flex;align-items:center;justify-content:center;cursor:pointer;z-index:2;transition:.15s}
.modal-v2-close:hover{background:var(--red-bg);color:var(--red-t);border-color:rgba(239,68,68,.25)}
.modal-v2-icon{width:42px;height:42px;border-radius:13px;background:linear-gradient(135deg,var(--purple),#6D48D6);display:flex;align-items:center;justify-content:center;color:#fff;font-size:19px;margin-bottom:10px;position:relative;z-index:1;box-shadow:0 8px 18px rgba(139,92,246,.4)}
.modal-v2-title{font-size:15.5px;font-weight:800;color:var(--t1);position:relative;z-index:1;letter-spacing:-.01em}
.modal-v2-sub{font-size:10.5px;color:var(--t3);margin-top:3px;position:relative;z-index:1;line-height:1.6}
.modal-v2-body{padding:16px 22px 20px;border-top:1px solid var(--card-b)}
.modal-v2-field{margin-bottom:11px}
.modal-v2-field label{display:flex;align-items:center;gap:5px;font-size:9.5px;font-weight:800;color:var(--t2);text-transform:uppercase;letter-spacing:.06em;margin-bottom:6px}
.modal-v2-field label i{color:var(--purple);font-size:13px}
.modal-v2-input-wrap{position:relative}
.modal-v2-input-wrap>i{position:absolute;right:13px;top:50%;transform:translateY(-50%);color:var(--t3);font-size:14px;pointer-events:none;transition:.15s;z-index:1}
.modal-v2-input{width:100%;padding:9px 38px 9px 13px;border-radius:11px;border:1px solid var(--card-b);background:rgba(0,0,0,.2);color:var(--t1);font-family:inherit;font-size:12.5px;outline:none;transition:.18s}
[data-theme="light"] .modal-v2-input{background:rgba(124,58,237,.04)}
.modal-v2-input::placeholder{color:var(--t3)}
.modal-v2-input:focus{border-color:rgba(139,92,246,.55);box-shadow:0 0 0 3px rgba(139,92,246,.12);background:rgba(0,0,0,.28)}
[data-theme="light"] .modal-v2-input:focus{background:#fff}
.modal-v2-input:focus~i{color:var(--purple)}
.modal-v2-hint{background:rgba(59,130,246,.08);border:1px solid rgba(59,130,246,.18);border-radius:11px;padding:9px 12px;font-size:10px;color:var(--t2);display:flex;gap:7px;align-items:flex-start;line-height:1.6;margin-top:2px}
.modal-v2-hint i{font-size:14px;color:var(--accent);margin-top:1px;flex-shrink:0}
.modal-v2-footer{display:flex;gap:8px;margin-top:15px}
.modal-v2-btn-cancel{flex:.75;justify-content:center;padding:10px;border-radius:11px;background:transparent;border:1px solid var(--card-b);color:var(--t2);font-family:inherit;font-size:12px;font-weight:700;cursor:pointer;transition:.15s;display:flex;align-items:center}
.modal-v2-btn-cancel:hover{background:var(--accent-d);color:var(--t1)}
.modal-v2-btn-submit{flex:1;justify-content:center;padding:10px;border-radius:11px;background:linear-gradient(135deg,var(--purple),#6D48D6);color:#fff;border:none;font-family:inherit;font-size:12px;font-weight:800;cursor:pointer;display:flex;align-items:center;gap:6px;box-shadow:0 6px 18px rgba(139,92,246,.4);transition:.18s}
.modal-v2-btn-submit:hover{transform:translateY(-2px);box-shadow:0 10px 24px rgba(139,92,246,.5)}
.modal-v2-btn-submit:active{transform:translateY(0) scale(.98)}

/* ══════ مودال انتخاب کانال - نسخه پیشرفته ══════ */
.lmodal-head{background:linear-gradient(155deg,var(--accent-d) 0%,transparent 70%);padding:22px 24px 18px;position:relative;border-bottom:1px solid var(--card-b)}
.lmodal-icon-row{display:flex;align-items:center;gap:12px;position:relative;z-index:1}
.lmodal-icon{width:44px;height:44px;border-radius:13px;background:linear-gradient(135deg,var(--accent),var(--accent2));display:flex;align-items:center;justify-content:center;color:#fff;font-size:19px;flex-shrink:0;box-shadow:0 6px 16px rgba(59,130,246,.35)}
.lmodal-title-v2{font-size:14.5px;font-weight:800;color:var(--t1)}
.lmodal-sub-v2{font-size:10.5px;color:var(--t3);margin-top:2px}
.lmodal-search{margin-top:14px;position:relative}
.lmodal-search input{width:100%;padding:10px 38px 10px 13px;border-radius:11px;border:1px solid var(--card-b);background:rgba(0,0,0,.2);color:var(--t1);font-family:inherit;font-size:12px;outline:none}
[data-theme="light"] .lmodal-search input{background:#fff}
.lmodal-search input:focus{border-color:rgba(59,130,246,.5);box-shadow:0 0 0 3px rgba(59,130,246,.1)}
.lmodal-search i{position:absolute;left:12px;top:50%;transform:translateY(-50%);color:var(--t3);font-size:14px}
.lmodal-quickbar{display:flex;gap:8px;margin-top:11px;position:relative;z-index:1}
.lmodal-qbtn{font-size:10px;font-weight:700;padding:5px 11px;border-radius:8px;background:var(--accent-d);color:var(--accent2);border:1px solid var(--card-b);cursor:pointer;transition:.15s;font-family:inherit}
.lmodal-qbtn:hover{background:rgba(59,130,246,.2)}
.lmodal-count{margin-right:auto;font-size:10.5px;color:var(--t3);display:flex;align-items:center}

.lmodal-list{padding:10px 14px;max-height:360px;overflow-y:auto}
.lrow-v2{display:flex;align-items:center;gap:11px;padding:11px 12px;border-radius:13px;cursor:pointer;transition:.15s;margin-bottom:4px;border:1px solid transparent}
.lrow-v2:hover{background:var(--accent-d)}
.lrow-v2.checked{background:rgba(59,130,246,.1);border-color:rgba(59,130,246,.25)}
.lrow-v2-check{width:20px;height:20px;border-radius:7px;border:2px solid var(--card-b);flex-shrink:0;display:flex;align-items:center;justify-content:center;transition:.15s;background:rgba(0,0,0,.14)}
.lrow-v2.checked .lrow-v2-check{background:var(--accent);border-color:var(--accent)}
.lrow-v2-check i{font-size:12px;color:#fff;opacity:0;transform:scale(.5);transition:.15s}
.lrow-v2.checked .lrow-v2-check i{opacity:1;transform:scale(1)}
.lrow-v2-avatar{width:34px;height:34px;border-radius:10px;background:var(--accent-d);color:var(--accent);display:flex;align-items:center;justify-content:center;font-size:14px;flex-shrink:0}
.lrow-v2.checked .lrow-v2-avatar{background:var(--accent);color:#fff}
.lrow-v2-info{flex:1;min-width:0}
.lrow-v2-name{font-size:12.5px;font-weight:700;color:var(--t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.lrow-v2-meta{font-size:9.5px;color:var(--t3);margin-top:2px;display:flex;align-items:center;gap:6px}
.lrow-v2-status{font-size:9px;font-weight:800;padding:3px 9px;border-radius:20px;flex-shrink:0;white-space:nowrap}
.lrow-v2-status.on{background:var(--green-bg);color:var(--green-t)}
.lrow-v2-status.off{background:var(--red-bg);color:var(--red-t)}

.lmodal-footer{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:16px 24px;border-top:1px solid var(--card-b)}
.lmodal-footer-info{font-size:10.5px;color:var(--t3);display:flex;align-items:center;gap:6px}
.lmodal-footer-info i{color:var(--accent)}
.lmodal-footer-btns{display:flex;gap:8px}

@media(max-width:500px){.sub-grid{grid-template-columns:1fr}.sub-card-stats{grid-template-columns:repeat(3,1fr)}}

.modal-bg{display:none;position:fixed;inset:0;background:rgba(0,0,0,.6);z-index:500;align-items:center;justify-content:center;backdrop-filter:blur(4px)}
.modal-bg.open{display:flex}
.modal{background:var(--card);border:1px solid var(--card-b);border-radius:20px;padding:28px 26px;max-width:520px;width:calc(100% - 32px);max-height:90vh;overflow-y:auto;position:relative;animation:fi .2s ease}
.modal-close{position:absolute;top:14px;left:14px;background:var(--accent-d);border:1px solid var(--card-b);color:var(--t2);width:30px;height:30px;border-radius:8px;font-size:16px;display:flex;align-items:center;justify-content:center;cursor:pointer;border:none}
.modal-title{font-size:16px;font-weight:700;color:var(--t1);margin-bottom:18px;display:flex;align-items:center;gap:8px}
.modal-title i{color:var(--accent)}
.lrow{display:flex;align-items:center;gap:8px;padding:7px 0;border-bottom:1px solid rgba(59,130,246,.05)}
.lrow:last-child{border-bottom:none}
.lrow-check{width:16px;height:16px;border-radius:4px;cursor:pointer;accent-color:var(--accent)}
.lrow-label{flex:1;font-size:12px;color:var(--t1)}
.lrow-badge{font-size:9px;padding:2px 7px;border-radius:5px;background:var(--green-bg);color:var(--green-t);font-weight:700}
.toast{position:fixed;bottom:22px;left:50%;transform:translateX(-50%) translateY(40px);background:var(--card);border:1px solid var(--card-b);color:var(--t1);border-radius:10px;padding:10px 18px;font-size:12.5px;opacity:0;transition:all .25s;z-index:999;pointer-events:none;display:flex;align-items:center;gap:8px;box-shadow:var(--shadow);white-space:nowrap}
.toast.show{opacity:1;transform:translateX(-50%) translateY(0)}
.toast.ok{border-color:rgba(16,185,129,.3);background:var(--green-bg);color:var(--green-t)}
.toast.err{border-color:rgba(239,68,68,.3);background:var(--red-bg);color:var(--red-t)}
.dash-footer{border-top:1px solid var(--card-b);margin-top:14px;padding-top:14px;display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:8px}
.df-text{font-size:10px;color:var(--t3)}
.df-link{font-size:11.5px;color:var(--accent2);display:flex;align-items:center;gap:5px;font-weight:600}

/* ══════ کانال‌ها - طراحی ردیفی حرفه‌ای ══════ */
.cfg-grid{display:flex;flex-direction:column;gap:10px}
.cfg-card{background:var(--card);border:1px solid var(--card-b);border-radius:14px;padding:0;transition:all .2s cubic-bezier(.4,0,.2,1);position:relative;overflow:hidden}
.cfg-card:hover{border-color:var(--card-bh);box-shadow:0 6px 24px rgba(0,0,0,.18)}
.cfg-card.is-off{opacity:.6}
.cfg-card.is-exp{opacity:.78}
.cfg-row{display:flex;align-items:center;gap:16px;padding:14px 18px}
.cfg-status-dot{width:9px;height:9px;border-radius:50%;background:var(--green);flex-shrink:0;box-shadow:0 0 0 3px var(--green-bg)}
.cfg-card.is-off .cfg-status-dot{background:var(--red);box-shadow:0 0 0 3px var(--red-bg)}
.cfg-card.is-exp .cfg-status-dot{background:var(--amber);box-shadow:0 0 0 3px var(--amber-bg)}
.cfg-identity{display:flex;flex-direction:column;gap:3px;min-width:150px;flex-shrink:0}
.cfg-label{font-size:13.5px;font-weight:700;color:var(--t1);display:flex;align-items:center;gap:7px}
.cfg-sub-meta{display:flex;align-items:center;gap:8px;font-size:10px;color:var(--t3)}
.cfg-uuid-mini{font-family:ui-monospace,monospace;font-size:9.5px;color:var(--accent2);background:var(--accent-d);padding:2px 7px;border-radius:5px;cursor:pointer;transition:.15s}
.cfg-uuid-mini:hover{background:rgba(59,130,246,.2)}
.cfg-divider-v{width:1px;align-self:stretch;background:var(--card-b);flex-shrink:0}
.cfg-usage-col{flex:1;min-width:160px;display:flex;flex-direction:column;gap:5px}
.ubar{height:5px;border-radius:4px;background:rgba(59,130,246,0.1);overflow:hidden}
.ubar-f{height:100%;border-radius:4px;transition:width .4s ease}
.utxt{font-size:10px;color:var(--t3);display:flex;justify-content:space-between}
.cfg-exp-col{flex-shrink:0;min-width:110px}
.cfg-badges-col{display:flex;flex-direction:column;gap:5px;flex-shrink:0;align-items:flex-end}
.cfg-actions{display:flex;gap:5px;flex-shrink:0}
.proto-chip{font-size:9px;padding:3px 8px;border-radius:6px;font-weight:700;white-space:nowrap}
.pc-ws{background:var(--accent-d);color:var(--accent2)}
.pc-duplex{background:var(--purple-bg);color:#A78BFA}
.pc-ultra{background:var(--green-bg);color:var(--green-t)}
.cfg-sub-tag{font-size:9.5px;color:var(--t3);display:flex;align-items:center;gap:4px;white-space:nowrap}
.cfg-sub-tag i{color:var(--purple);font-size:11px}
.tog{width:19px;height:30px;border-radius:19px;background:rgba(100,116,139,0.25);position:relative;cursor:pointer;transition:.2s;flex-shrink:0;border:none}
.tog::after{content:'';position:absolute;width:13px;height:13px;border-radius:50%;background:#fff;left:3px;top:3px;transition:.2s;box-shadow:0 1px 3px rgba(0,0,0,.3)}
.tog.on::after{top:14px}
.tog.on{background:var(--green)}

@media(max-width:880px){
  .cfg-row{flex-wrap:wrap}
  .cfg-divider-v{display:none}
  .cfg-usage-col{min-width:100%;order:5}
}

/* ── زیر ۷۶۸px: تبدیل کامل به کارت موبایل ── */
@media(max-width:768px){
  .cfg-grid{display:grid;grid-template-columns:1fr;gap:13px}
  .cfg-card{border-radius:16px}
  .cfg-row{flex-direction:column;align-items:stretch;gap:12px;padding:16px}
  .cfg-row-top{display:flex;align-items:center;justify-content:space-between;gap:10px}
  .cfg-identity{min-width:0;flex:1}
  .cfg-usage-col{min-width:0}
  .cfg-exp-col{min-width:0}
  .cfg-badges-col{flex-direction:row;align-items:center;flex-wrap:wrap}
  .cfg-actions{flex-wrap:wrap;border-top:1px solid var(--card-b);padding-top:10px;margin-top:2px;width:100%}
}

/* ══════ اتصالات فعال با IP ══════ */
.conn-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:12px}
.conn-card{background:var(--card);border:1px solid var(--card-b);border-radius:16px;padding:15px 17px;transition:.2s;position:relative;overflow:hidden}
.conn-card:hover{border-color:var(--card-bh);transform:translateY(-1px)}
.conn-card::before{content:'';position:absolute;top:0;right:0;width:3px;height:100%;background:var(--green)}
.conn-ip-row{display:flex;align-items:center;gap:8px;margin-bottom:10px}
.conn-ip-icon{width:32px;height:32px;border-radius:9px;background:var(--green-bg);color:var(--green-t);display:flex;align-items:center;justify-content:center;font-size:15px;flex-shrink:0}
.conn-ip{font-family:ui-monospace,monospace;font-size:13px;font-weight:700;color:var(--t1)}
.conn-label{font-size:10.5px;color:var(--t3);margin-top:1px}
.conn-meta{display:flex;justify-content:space-between;align-items:center;font-size:10px;color:var(--t3);padding-top:10px;border-top:1px solid var(--card-b)}

/* ══════ لاگ فعالیت‌ها ══════ */
.log-timeline{display:flex;flex-direction:column}
.log-item{display:flex;gap:12px;padding:11px 0;border-bottom:1px solid rgba(59,130,246,.05);position:relative}
.log-item:last-child{border-bottom:none}
.log-ic{width:30px;height:30px;border-radius:9px;display:flex;align-items:center;justify-content:center;font-size:14px;flex-shrink:0}
.log-ic.ok{background:var(--green-bg);color:var(--green-t)}
.log-ic.err{background:var(--red-bg);color:var(--red-t)}
.log-ic.warn{background:var(--amber-bg);color:var(--amber-t)}
.log-ic.info{background:var(--accent-d);color:var(--accent2)}
.log-body{flex:1;min-width:0}
.log-msg{font-size:12.5px;color:var(--t1);line-height:1.6}
.log-time{font-size:9.5px;color:var(--t3);margin-top:2px;display:flex;align-items:center;gap:5px}
.log-kind{font-size:8.5px;padding:1px 7px;border-radius:10px;background:var(--accent-d);color:var(--accent2);font-weight:700;text-transform:uppercase;letter-spacing:.04em}
.erow{padding:9px 0;border-bottom:1px solid rgba(59,130,246,.05)}
.erow:last-child{border-bottom:none}
.etime{color:var(--t3);font-size:9.5px;margin-bottom:3px;display:flex;align-items:center;gap:4px}
.emsg{color:var(--red-t);font-family:ui-monospace,monospace;background:var(--red-bg);padding:6px 9px;border-radius:6px;word-break:break-all;font-size:10.5px}

@media(max-width:1050px){
  .sidebar{transform:translateX(100%)}
  .sidebar.open{transform:translateX(0);box-shadow:-10px 0 40px rgba(0,0,0,.4)}
  .sb-close{display:flex}
  .main{margin-right:0;padding-top:70px}
  .mob-top{display:flex}
  .metrics{grid-template-columns:1fr 1fr}
  .g2,.g3{grid-template-columns:1fr}
}
@media(max-width:500px){
  .metrics{grid-template-columns:1fr}
  .main{padding:62px 12px 50px}
  .sub-grid,.cfg-grid,.conn-grid{grid-template-columns:1fr}
}
</style>
</head>
<body>
<div class="toast" id="toast"></div>
<div class="modal-bg" id="modal-links">
  <div class="modal-v2" style="max-width:500px">
    <div class="lmodal-head">
      <button class="modal-v2-close" onclick="closeModal('modal-links')"><i class="ti ti-x"></i></button>
      <div class="lmodal-icon-row">
        <div class="lmodal-icon"><i class="ti ti-link-plus"></i></div>
        <div>
          <div class="lmodal-title-v2">مدیریت کانال‌های <span id="modal-sub-name" style="color:var(--accent2)">—</span></div>
          <div class="lmodal-sub-v2">کانال‌هایی که می‌خواهید در این گروه باشند را انتخاب کنید</div>
        </div>
      </div>
      <div class="lmodal-search">
        <i class="ti ti-search"></i>
        <input type="text" id="lmodal-search-inp" placeholder="جستجوی کانال..." oninput="filterLmodal(this.value)">
      </div>
      <div class="lmodal-quickbar">
        <button class="lmodal-qbtn" onclick="lmodalSelectAll(true)"><i class="ti ti-checks"></i> انتخاب همه</button>
        <button class="lmodal-qbtn" onclick="lmodalSelectAll(false)"><i class="ti ti-x"></i> لغو همه</button>
        <span class="lmodal-count" id="lmodal-count">۰ انتخاب شده</span>
      </div>
    </div>
    <div class="lmodal-list" id="modal-links-body">در حال بارگذاری...</div>
    <div class="lmodal-footer">
      <div class="lmodal-footer-info"><i class="ti ti-info-circle"></i> تغییرات بلافاصله اعمال می‌شود</div>
      <div class="lmodal-footer-btns">
        <button class="btn btn-o" onclick="closeModal('modal-links')">بستن</button>
        <button class="btn btn-p" id="modal-save-btn" onclick="saveSubLinks()"><i class="ti ti-check"></i> ذخیره</button>
      </div>
    </div>
  </div>
</div>
<div class="modal-bg" id="modal-create-sub">
  <div class="modal-v2">
    <div class="modal-v2-head">
      <button class="modal-v2-close" onclick="closeModal('modal-create-sub')"><i class="ti ti-x"></i></button>
      <div class="modal-v2-icon"><i class="ti ti-folder-plus"></i></div>
      <div class="modal-v2-title">ساخت گروه جدید</div>
      <div class="modal-v2-sub">یک صفحه پابلیک مجزا برای مدیریت کانال‌ها بسازید</div>
    </div>
    <div class="modal-v2-body">
      <div class="modal-v2-field">
        <label><i class="ti ti-tag"></i> نام گروه</label>
        <input class="modal-v2-input" id="ns-name" placeholder="مثلاً: کانال تلگرام">
      </div>
      <div class="modal-v2-field">
        <label><i class="ti ti-align-left"></i> توضیحات (اختیاری)</label>
        <input class="modal-v2-input" id="ns-desc" placeholder="توضیح کوتاه درباره این گروه">
      </div>
      <div class="modal-v2-field" style="margin-bottom:0">
        <label><i class="ti ti-lock"></i> رمز صفحه پابلیک (اختیاری)</label>
        <input class="modal-v2-input" id="ns-pw" type="password" placeholder="خالی بگذارید = بدون رمز">
      </div>
      <div class="cl" style="margin-top:14px"><i class="ti ti-info-circle"></i><span>صفحه پابلیک این گروه با یک لینک منحصر‌به‌فرد در اینترنت در دسترس خواهد بود.</span></div>
      <div class="modal-v2-footer">
        <button class="btn btn-o" onclick="closeModal('modal-create-sub')" style="flex:.6">انصراف</button>
        <button class="btn btn-pur" onclick="createSub()"><i class="ti ti-folder-plus"></i> ساخت گروه</button>
      </div>
    </div>
  </div>
</div>
<div class="modal-bg" id="modal-edit-link">
  <div class="modal">
    <button class="modal-close" onclick="closeModal('modal-edit-link')"><i class="ti ti-x"></i></button>
    <div class="modal-title"><i class="ti ti-edit"></i> ویرایش کانال</div>
    <input type="hidden" id="el-uuid">
    <div class="fg" style="margin-bottom:13px"><label>عنوان</label><input class="fi" id="el-label" style="width:100%"></div>
    <div class="form-row" style="margin-bottom:13px">
      <div class="fg" style="flex:1"><label>سهمیه (0 = نامحدود)</label><input class="fi" id="el-val" type="number" min="0" step="0.1" style="width:100%"></div>
      <div class="fg"><label>واحد</label><select class="fs" id="el-unit"><option value="GB">GB</option><option value="MB">MB</option></select></div>
    </div>
    <div class="fg" style="margin-bottom:13px"><label>انقضا (روز از الان، 0 = بدون تغییر/نامحدود)</label><input class="fi" id="el-exp" type="number" min="0" step="1" style="width:100%"></div>
    <div class="fg" style="margin-bottom:13px"><label>یادداشت</label><input class="fi" id="el-note" style="width:100%"></div>
    <div class="form-row" style="margin-bottom:13px">
      <div class="fg" style="flex:1"><label>Fingerprint (uTLS)</label>
        <select class="fs" id="el-fp" style="width:100%">
          <option value="chrome">chrome</option>
          <option value="firefox">firefox</option>
          <option value="safari">safari</option>
          <option value="ios">ios</option>
          <option value="android">android</option>
          <option value="edge">edge</option>
          <option value="360">360</option>
          <option value="qq">qq</option>
          <option value="random">random</option>
          <option value="randomized">randomized</option>
        </select>
      </div>
      <div class="fg" style="flex:1"><label>ALPN (خالی = پیش‌فرض)</label><input class="fi" id="el-alpn" placeholder="مثلاً: h2,http/1.1" style="width:100%"></div>
    </div>
    <div class="form-row" style="margin-bottom:13px">
      <div class="fg" style="flex:1"><label>آی‌پی تمیز / Address</label><input class="fi" id="el-addr" placeholder="پیش‌فرض پنل" style="width:100%;direction:ltr"></div>
      <div class="fg" style="flex:1"><label>SNI سفارشی</label><input class="fi" id="el-sni" placeholder="پیش‌فرض پنل" style="width:100%;direction:ltr"></div>
    </div>
    <div class="form-row" style="margin-bottom:16px">
      <div class="fg" style="flex:1"><label>Host هدر</label><input class="fi" id="el-host" placeholder="پیش‌فرض پنل" style="width:100%;direction:ltr"></div>
      <div class="fg" style="flex:1"><label>پروکسی خروجی اختصاصی (تغییر کشور)</label><input class="fi" id="el-outbound-proxy" placeholder="socks5://user:pass@ip:port یا http://ip:port" style="width:100%;direction:ltr"></div>
    </div>
    <div class="form-row" style="margin-bottom:16px">
      <div class="fg" style="flex:1"><label>پورت اتصال</label><input class="fi" id="el-port" type="number" min="1" max="65535" style="width:100%"></div>
      <div class="fg" style="flex:1"><label>محدودیت آی‌پی (0 = نامحدود)</label><input class="fi" id="el-iplimit" type="number" min="0" step="1" style="width:100%"></div>
    </div>
    <div class="form-row" style="margin-bottom:16px">
      <div class="fg" style="flex:1"><label>محدودیت سرعت (0 = نامحدود)</label><input class="fi" id="el-speed" type="number" min="0" step="0.5" style="width:100%"></div>
      <div class="fg"><label>واحد</label><select class="fs" id="el-speed-unit"><option value="MBIT">Mbps</option><option value="KB">KB/s</option><option value="MB">MB/s</option></select></div>
    </div>
    <div class="cl"><i class="ti ti-info-circle"></i><span>برای حفظ انقضای فعلی، فیلد انقضا را صفر بگذارید.</span></div>
    <div style="margin-top:16px;display:flex;gap:8px;justify-content:flex-end">
      <button class="btn btn-o" onclick="closeModal('modal-edit-link')">انصراف</button>
      <button class="btn btn-p" onclick="saveEditLink()"><i class="ti ti-check"></i> ذخیره تغییرات</button>
    </div>
  </div>
</div>
<div class="mob-top">
  <div class="ml">
    <div class="mob-logo"><img src="data:image/png;base64,__LOGO_B64__" alt="Edge"></div>
    <span class="mob-title">Edge Panel</span>
  </div>
  <div class="mob-right">
    <button class="theme-mob" id="theme-mob-btn" onclick="toggleTheme()"><i class="ti ti-sun" id="theme-mob-icon"></i></button>
    <button class="menu-btn" id="open-sb"><i class="ti ti-menu-2"></i></button>
  </div>
</div>
<div class="overlay" id="overlay"></div>
<aside class="sidebar" id="sb">
  <button class="sb-close" id="close-sb"><i class="ti ti-x"></i></button>
  <div class="logo">
    <div class="logo-img"><img src="data:image/png;base64,__LOGO_B64__" alt="Edge"></div>
    <div><div class="logo-name">Edge Panel</div><div class="logo-sub">v11</div></div>
  </div>
  <div class="nav-wrap">
    <div class="nav-sec">پنل</div>
    <div class="nav-it on" data-pg="overview"><i class="ti ti-layout-dashboard"></i> داشبورد</div>
    <div class="nav-it" data-pg="links"><i class="ti ti-link-plus"></i> کانال‌ها <span class="nav-badge" id="links-nb">0</span></div>
    <div class="nav-it" data-pg="scanner"><i class="ti ti-radar-2"></i> اسکنر IP تمیز</div>
    <div class="nav-it" data-pg="subgroups"><i class="ti ti-folders"></i> گروه‌های باندل <span class="nav-badge" id="groups-nb">0</span></div>
    <div class="nav-it" data-pg="subscriptions"><i class="ti ti-rss"></i> باندلسکریپشن</div>
    <div class="nav-it" data-pg="traffic"><i class="ti ti-chart-area"></i> ترافیک</div>
    <div class="nav-it" data-pg="connections"><i class="ti ti-plug-connected"></i> اتصالات <span class="nav-badge" id="conns-nb">0</span></div>
    <div class="nav-sec">سیستم</div>
    <div class="nav-it" data-pg="security"><i class="ti ti-shield-lock"></i> امنیت</div>
    <div class="nav-it" data-pg="logs"><i class="ti ti-history"></i> لاگ فعالیت‌ها</div>
    <div class="nav-it" data-pg="errors"><i class="ti ti-alert-triangle"></i> خطاها</div>
    <div class="nav-it" data-pg="testws"><i class="ti ti-wifi"></i> تست WebSocket</div>
    <div class="nav-it" data-pg="settings"><i class="ti ti-settings"></i> تنظیمات</div>
  </div>
  <div class="sb-foot">
    <button class="theme-btn" onclick="toggleTheme()"><i class="ti ti-moon" id="theme-icon"></i> <span id="theme-label">تم روشن</span></button>
    
    <button class="logout-btn" id="logout-btn"><i class="ti ti-logout"></i> خروج</button>
  </div>
</aside>
<main class="main">
<section class="pg on" id="pg-overview">
  <div class="topbar">
    <div><div class="tb-title"><i class="ti ti-layout-dashboard"></i> داشبورد</div><div class="tb-sub" id="last-upd">در حال بارگذاری...</div></div>
    <div class="tb-right">
      <span class="badge bg-green"><span class="dot dg pulse"></span> فعال</span>
      <span class="badge bg-blue" id="uptime-badge">—</span>
      <button class="btn btn-p btn-sm" onclick="refreshAll()"><i class="ti ti-refresh"></i> رفرش</button>
    </div>
  </div>
  <div class="metrics">
    <div class="metric"><div class="m-icon"><i class="ti ti-plug-connected"></i></div><div class="m-label">اتصالات فعال</div><div class="m-val" id="m-conns">—</div><div class="m-sub"><span class="dot dg pulse"></span> WebSocket / DUPLEX زنده</div></div>
    <div class="metric"><div class="m-icon"><i class="ti ti-transfer"></i></div><div class="m-label">کل ترافیک</div><div class="m-val" id="m-traffic">—<span class="m-unit">MB</span></div><div class="m-sub">از راه‌اندازی</div></div>
    <div class="metric suc"><div class="m-icon suc"><i class="ti ti-link"></i></div><div class="m-label">کانال فعال</div><div class="m-val" id="m-alinks">—</div><div class="m-sub" id="m-lsub">از کل</div></div>
    <div class="metric pur"><div class="m-icon pur"><i class="ti ti-folders"></i></div><div class="m-label">گروه‌های باندل</div><div class="m-val" id="m-groups">—</div><div class="m-sub">فعال</div></div>
  </div>
  <div class="edge-box">
    <div class="vl-header">
      <div class="vl-title"><i class="ti ti-link"></i> لینک پیش‌فرض (بدون محدودیت)</div>
      <span class="badge bg-blue"><span class="dot db"></span> TLS 443 · WS</span>
    </div>
    <div class="vl-code" id="edge-main">در حال دریافت...</div>
    <div class="vl-actions">
      <button class="btn btn-p" onclick="cpText('edge-main')"><i class="ti ti-copy"></i> کپی</button>
      <button class="btn btn-g" onclick="qrFor('edge-main')"><i class="ti ti-qrcode"></i> QR</button>
      <button class="btn btn-o" onclick="navTo('links')"><i class="ti ti-link-plus"></i> کانال محدود</button>
      <button class="btn btn-pur" onclick="navTo('subgroups')"><i class="ti ti-folders"></i> گروه‌های باندل</button>
    </div>
  </div>
  <div class="g3">
    <div class="card"><div class="card-title"><i class="ti ti-chart-area"></i> ترافیک ساعتی (MB)</div><div class="ch"><canvas id="ch1"></canvas></div></div>
    <div class="card"><div class="card-title"><i class="ti ti-chart-donut"></i> توزیع</div><div class="ch-sm"><canvas id="ch2"></canvas></div></div>
  </div>
  <div class="g2">
    <div class="card">
      <div class="card-title"><i class="ti ti-activity"></i> وضعیت سرویس</div>
      <div class="sr"><span class="sr-k"><i class="ti ti-shield-check"></i> UUID Auth</span><span class="sr-v" style="color:var(--green-t)">● فعال · سخت‌گیرانه</span></div>
      <div class="sr"><span class="sr-k"><i class="ti ti-circle-check"></i> EDGE / WS Stream</span><span class="sr-v" style="color:var(--green-t)">● فعال</span></div>
      <div class="sr"><span class="sr-k"><i class="ti ti-bolt"></i> Siz10a DUPLEX Ultra</span><span class="sr-v" style="color:var(--green-t)">● فعال · 3 mode</span></div>
      <div class="sr"><span class="sr-k"><i class="ti ti-folders"></i> Sub Groups</span><span class="sr-v" style="color:var(--green-t)">● فعال v9</span></div>
      <div class="sr"><span class="sr-k"><i class="ti ti-rss"></i> Subscription API</span><span class="sr-v" style="color:var(--green-t)">● فعال</span></div>
      <div class="sr"><span class="sr-k"><i class="ti ti-clock"></i> آپتایم</span><span class="sr-v" id="uptime-inline">—</span></div>
      <div class="sr" style="flex-direction:column;align-items:flex-start;gap:4px">
        <div style="width:100%;display:flex;justify-content:space-between"><span class="sr-k"><i class="ti ti-gauge"></i> بار نسبی</span><span class="sr-v" id="bw-pct">—%</span></div>
        <div class="spbar" style="width:100%"><div class="spfill" id="bw-bar" style="width:0%"></div></div>
      </div>
    </div>
    <div class="card">
      <div class="card-title"><i class="ti ti-list"></i> خلاصه کانال‌ها <span class="ml-auto badge bg-blue" id="lsummary-badge">۰</span></div>
      <div id="lsummary">—</div>
    </div>
  </div>
  <div class="dash-footer">
    <span class="df-text">Edge Runtime v11</span>
    
    
  </div>
</section>
<section class="pg" id="pg-links">
  <div class="topbar">
    <div><div class="tb-title"><i class="ti ti-link-plus"></i> کانال‌ها</div><div class="tb-sub">ساخت و مدیریت کانال با سهمیه، انقضا و گروه‌بندی</div></div>
    <div class="tb-right"><span class="badge bg-blue" id="links-pg-cnt">۰ کانال</span></div>
  </div>
  <div class="create-panel">
    <div class="cp-head">
      <div class="cp-head-icon"><i class="ti ti-square-rounded-plus"></i></div>
      <div class="cp-head-text">
        <div class="cp-head-title">ساخت کانال جدید</div>
        <div class="cp-head-sub">UUID تصادفی · سهمیه، انقضا و پروتکل رو انتخاب کن</div>
      </div>
    </div>
    <div class="cp-body">
      <div class="cp-row">
        <div class="cp-block">
          <div class="cp-block-label"><i class="ti ti-id-badge-2"></i> شناسه کانال</div>
          <input class="cp-input-full" id="nl-label" placeholder="مثلاً: کاربر علی">
          <div class="cp-mini-row">
            <input class="cp-input-full" id="nl-note" placeholder="یادداشت (اختیاری)">
          </div>
        </div>
        <div class="cp-block">
          <div class="cp-block-label"><i class="ti ti-folders"></i> گروه باندل و انقضا</div>
          <select class="cp-input-full fs" id="nl-sub"><option value="">— بدون گروه —</option></select>
          <div class="cp-mini-row">
            <input class="cp-input-full" id="nl-exp" type="number" min="0" step="1" placeholder="انقضا (روز) · 0 = نامحدود">
          </div>
          <div class="chip-row" id="exp-chips">
            <span class="chip" onclick="setExpiry(0,this)">نامحدود</span>
            <span class="chip" onclick="setExpiry(7,this)">۷ روز</span>
            <span class="chip active" onclick="setExpiry(30,this)">۳۰ روز</span>
            <span class="chip" onclick="setExpiry(90,this)">۹۰ روز</span>
          </div>
        </div>
      </div>
      <div class="cp-block mb16">
        <div class="cp-block-label"><i class="ti ti-gauge"></i> سهمیه ترافیک</div>
        <div class="cp-quota-inputs">
          <input class="cp-input-full" id="nl-val" type="number" min="0" step="0.1" placeholder="0 = نامحدود">
          <select class="cp-input-full fs" id="nl-unit"><option value="GB">GB</option><option value="MB" selected>MB</option></select>
        </div>
        <div class="chip-row" id="quota-chips">
          <span class="chip" onclick="setQuota(0,'GB',this)">نامحدود</span>
          <span class="chip" onclick="setQuota(500,'MB',this)">۵۰۰ MB</span>
          <span class="chip active" onclick="setQuota(1,'GB',this)">۱ GB</span>
          <span class="chip" onclick="setQuota(5,'GB',this)">۵ GB</span>
          <span class="chip" onclick="setQuota(10,'GB',this)">۱۰ GB</span>
          <span class="chip" onclick="setQuota(50,'GB',this)">۵۰ GB</span>
        </div>
      </div>
      <div class="cp-block mb16">
        <div class="cp-block-label"><i class="ti ti-plug-connected"></i> پروتکل انتقال</div>
        <select id="nl-proto" style="display:none">
          <option value="edge-ws">EDGE / WebSocket</option>
          <option value="duplex-packet">DUPLEX Ultra · packet-up</option>
          <option value="duplex-stream">DUPLEX Ultra · stream-up</option>
          <option value="duplex-auto" selected>DUPLEX Ultra · auto</option>
        </select>
        <div class="proto-cards">
          <div class="proto-card" data-val="edge-ws" onclick="selectProto('edge-ws',this)">
            <div class="proto-card-check"><i class="ti ti-check"></i></div>
            <div class="proto-card-icon"><i class="ti ti-link"></i></div>
            <div class="proto-card-title">EDGE / WS</div>
            <div class="proto-card-desc">پایدار با IP تمیز و Worker</div>
          </div>
          <div class="proto-card" data-val="duplex-packet" onclick="selectProto('duplex-packet',this)">
            <div class="proto-card-check"><i class="ti ti-check"></i></div>
            <div class="proto-card-icon"><i class="ti ti-bolt"></i></div>
            <div class="proto-card-title">DUPLEX · packet-up</div>
            <div class="proto-card-desc">مستقیم / CDN اختصاصی</div>
          </div>
          <div class="proto-card" data-val="duplex-stream" onclick="selectProto('duplex-stream',this)">
            <div class="proto-card-check"><i class="ti ti-check"></i></div>
            <div class="proto-card-icon"><i class="ti ti-rocket"></i></div>
            <div class="proto-card-title">DUPLEX · stream-up</div>
            <div class="proto-card-desc">تاخیر پایین‌تر</div>
          </div>
          <div class="proto-card active" data-val="duplex-auto" onclick="selectProto('duplex-auto',this)">
            <div class="proto-card-check"><i class="ti ti-check"></i></div>
            <div class="proto-card-icon"><i class="ti ti-shield-bolt"></i></div>
            <div class="proto-card-title">DUPLEX · auto</div>
            <div class="proto-card-desc">ضد DPI و هوشمند (پیشنهادی)</div>
          </div>
        </div>
        <div class="cl" id="proto-worker-hint" style="display:none;margin-top:10px;margin-bottom:0"><i class="ti ti-info-circle"></i><span>دامنهٔ پیش‌فرض روی Cloudflare Worker (<code>*.workers.dev</code>) تنظیم شده است: کانال‌های <b>EDGE / WS</b> از IP تمیز + Worker عبور می‌کنند و کانال‌های <b>XHTTP</b> به‌صورت خودکار برای حداکثر پایداری مستقیم به سرور متصل می‌شوند.</span></div>
      </div>
      <div class="cp-row">
        <div class="cp-block">
          <div class="cp-block-label"><i class="ti ti-fingerprint"></i> Fingerprint (uTLS)</div>
          <select class="cp-input-full fs" id="nl-fp">
            <option value="chrome" selected>chrome</option>
            <option value="firefox">firefox</option>
            <option value="safari">safari</option>
            <option value="ios">ios</option>
            <option value="android">android</option>
            <option value="edge">edge</option>
            <option value="360">360</option>
            <option value="qq">qq</option>
            <option value="random">random</option>
            <option value="randomized">randomized</option>
          </select>
        </div>
        <div class="cp-block">
          <div class="cp-block-label"><i class="ti ti-antenna-bars-5"></i> ALPN</div>
          <select class="cp-input-full fs" id="nl-alpn-preset" onchange="onAlpnPresetChange()">
            <option value="">پیش‌فرض پروتکل</option>
            <option value="h2,http/1.1">h2,http/1.1</option>
            <option value="http/1.1">http/1.1</option>
            <option value="h2">h2</option>
            <option value="__custom__">دستی...</option>
          </select>
          <div class="cp-mini-row">
            <input class="cp-input-full" id="nl-alpn" placeholder="مقدار دستی ALPN" style="display:none">
          </div>
        </div>
      </div>
      <div class="cp-row mb16">
        <div class="cp-block">
          <div class="cp-block-label"><i class="ti ti-route"></i> پورت اتصال</div>
          <input class="cp-input-full" id="nl-port" type="number" min="1" max="65535" placeholder="443" value="443">
        </div>
        <div class="cp-block">
          <div class="cp-block-label"><i class="ti ti-users"></i> محدودیت آی‌پی / کاربر هم‌زمان</div>
          <input class="cp-input-full" id="nl-iplimit" type="number" min="0" step="1" placeholder="0 = نامحدود" value="0">
          <div class="chip-row" id="iplimit-chips">
            <span class="chip active" onclick="setIpLimit(0,this)">نامحدود</span>
            <span class="chip" onclick="setIpLimit(1,this)">۱ کاربر</span>
            <span class="chip" onclick="setIpLimit(2,this)">۲ کاربر</span>
            <span class="chip" onclick="setIpLimit(5,this)">۵ کاربر</span>
          </div>
        </div>
      </div>
      <div class="cp-row mb16">
        <div class="cp-block">
          <div class="cp-block-label"><i class="ti ti-world"></i> آی‌پی تمیز / Address (اختیاری)</div>
          <input class="cp-input-full" id="nl-addr" placeholder="خالی = پیش‌فرض تنظیمات" style="direction:ltr">
        </div>
        <div class="cp-block">
          <div class="cp-block-label"><i class="ti ti-shield"></i> SNI سفارشی (اختیاری)</div>
          <input class="cp-input-full" id="nl-sni" placeholder="خالی = پیش‌فرض تنظیمات" style="direction:ltr">
        </div>
        <div class="cp-block">
          <div class="cp-block-label"><i class="ti ti-server"></i> Host هدر (اختیاری)</div>
          <input class="cp-input-full" id="nl-host" placeholder="خالی = پیش‌فرض تنظیمات" style="direction:ltr">
        </div>
      </div>
      <div class="cp-row mb16">
        <div class="cp-block" style="flex:1">
          <div class="cp-block-label"><i class="ti ti-world-pin"></i> پروکسی خروجی اختصاصی کانال — تغییر کشور (اختیاری)</div>
          <input class="cp-input-full" id="nl-outbound-proxy" placeholder="خالی = پیش‌فرض تنظیمات · socks5://user:pass@ip:port یا http://ip:port" style="direction:ltr">
        </div>
      </div>
      <div class="cp-row mb16">
        <div class="cp-block" style="flex:1">
          <div class="cp-block-label"><i class="ti ti-gauge"></i> محدودیت سرعت</div>
          <div class="form-row">
            <input class="cp-input-full" id="nl-speed" type="number" min="0" step="0.5" placeholder="0 = نامحدود" value="0" style="flex:1">
            <select class="fs" id="nl-speed-unit" style="flex:0 0 100px">
              <option value="MBIT" selected>Mbps</option>
              <option value="KB">KB/s</option>
              <option value="MB">MB/s</option>
            </select>
          </div>
          <div class="chip-row" id="speed-chips">
            <span class="chip active" onclick="setSpeedLimit(0,this)">نامحدود</span>
            <span class="chip" onclick="setSpeedLimit(1,this)">۱ Mbps</span>
            <span class="chip" onclick="setSpeedLimit(5,this)">۵ Mbps</span>
            <span class="chip" onclick="setSpeedLimit(10,this)">۱۰ Mbps</span>
            <span class="chip" onclick="setSpeedLimit(25,this)">۲۵ Mbps</span>
          </div>
        </div>
      </div>
      <div class="cp-footer">
        <div class="cp-footer-note"><i class="ti ti-info-circle"></i> UUID کاملاً رندوم تولید می‌شود · فقط UUID‌های ثبت‌شده اجازه اتصال دارند · پروتکل پس از ساخت قابل تغییر نیست.</div>
        <button class="cp-submit-btn" onclick="createLink()"><i class="ti ti-link-plus"></i> ساخت کانال</button>
      </div>
    </div>
  </div>
  <div class="cfg-grid" id="links-grid"></div>
  <div class="empty" id="links-empty" style="display:none"><i class="ti ti-link-off"></i><p>هنوز کانالی وجود ندارد</p></div>
</section>
<section class="pg" id="pg-scanner">
  <div class="topbar">
    <div>
      <div class="tb-title"><i class="ti ti-radar-2"></i> اسکنر و مدیریت IP تمیز (Clean IP)</div>
      <div class="tb-sub">یافتن و تست IP ورودی بدون فیلتر برای کاربران ایران — IP خروجی همیشه همان IP سرور می‌ماند</div>
    </div>
    <div class="tb-right">
      <span class="badge bg-blue" id="sc-summary-badge">آماده</span>
    </div>
  </div>
  <div class="cl" style="margin-top:0;margin-bottom:14px">
    <i class="ti ti-info-circle"></i>
    <span>برای دور زدن فیلترینگ ایران روی دامنه‌ی Cloudflare: روی دکمه‌ی <b>«اسکن از اینترنت من (ایران)»</b> بزنید تا مرورگر خودتان مستقیم IPهای تمیز را از اینترنت ایران پینگ بگیرد و سریع‌ترین را روی سایت اعمال کنید. با فعال کردن استخر چندگانه، لینک سابسکریپشن به‌صورت خودکار برای همه IPهای استخر کانفیگ می‌سازد.</span>
  </div>
  <div class="card" style="margin-bottom:14px">
    <div class="card-title"><i class="ti ti-database"></i> استخر IP تمیز و ورودی فعال</div>
    <div class="form-row" style="margin-bottom:10px;align-items:center;flex-wrap:wrap;gap:12px">
      <div style="font-size:12px;color:var(--t2)">ورودی پیش‌فرض فعلی: <b id="sc-active-ip" style="font-family:ui-monospace,monospace;color:var(--accent)">—</b></div>
      <label style="display:flex;align-items:center;gap:6px;cursor:pointer;font-size:12px">
        <input type="checkbox" id="sc-multi-sub" onchange="toggleMultiIpSub(this.checked)">
        تولید لینک جدا برای همه IPهای استخر در سابسکریپشن (/e و /g)
      </label>
    </div>
    <div id="sc-pool-chips" style="display:flex;flex-wrap:wrap;gap:8px"></div>
    <div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:12px">
      <button class="btn btn-sm btn-p" id="sc-btn-pool-browser" onclick="rescanPoolBrowser()"><i class="ti ti-refresh"></i> اسکن مجدد استخر (از ایران)</button>
      <button class="btn btn-sm btn-o" id="sc-btn-pool-server" onclick="rescanPoolServer()"><i class="ti ti-server-cog"></i> تست استخر از سرور</button>
      <button class="btn btn-sm btn-g" id="sc-btn-pool-fastest" onclick="applyFastestPoolIp()" style="display:none"><i class="ti ti-bolt"></i> انتخاب سریع‌ترین IP استخر</button>
      <button class="btn btn-sm btn-d" id="sc-btn-pool-prune" onclick="pruneDeadPoolIps()" style="display:none"><i class="ti ti-trash"></i> حذف IPهای خراب استخر</button>
    </div>
    <div id="sc-pool-status" style="display:none;margin-top:10px"></div>
  </div>
  <div class="card" style="margin-bottom:14px">
    <div class="card-title"><i class="ti ti-search"></i> تنظیمات اسکن</div>
    <div class="form-row" style="margin-bottom:12px;flex-wrap:wrap;gap:10px">
      <div class="fg" style="flex:1;min-width:160px">
        <label>منبع IPها</label>
        <select class="fs" id="sc-source" style="width:100%" onchange="document.getElementById('sc-custom-wrap').style.display=this.value==='custom'?'block':'none'">
          <option value="community" selected>لیست IP تمیز ایران (گیت‌هاب)</option>
          <option value="cidr">رنج رسمی Cloudflare (تصادفی)</option>
          <option value="origin">آی‌پی‌های لبه دامنه فعلی سرور</option>
          <option value="custom">لیست دستی (IP یا CIDR)</option>
        </select>
      </div>
      <div class="fg" style="flex:1;min-width:140px">
        <label>اپراتور هدف</label>
        <select class="fs" id="sc-op" style="width:100%">
          <option value="ALL" selected>همه اپراتورها</option>
          <option value="MCI">همراه اول (MCI)</option>
          <option value="MTN">ایرانسل (MTN)</option>
          <option value="RTL">رایتل (RTL)</option>
          <option value="TCI">مخابرات (TCI)</option>
        </select>
      </div>
      <div class="fg" style="flex:0 0 110px">
        <label>تعداد تست</label>
        <select class="fs" id="sc-count" style="width:100%">
          <option value="15">۱۵ عدد</option>
          <option value="30" selected>۳۰ عدد</option>
          <option value="50">۵۰ عدد</option>
        </select>
      </div>
    </div>
    <div id="sc-custom-wrap" style="display:none;margin-bottom:12px">
      <label style="display:block;font-size:11px;color:var(--t2);margin-bottom:6px">هر خط یک IP یا رنج CIDR (مثال: 104.18.1.1 یا 172.64.0.0/24)</label>
      <textarea class="fi" id="sc-custom-text" rows="4" style="width:100%;direction:ltr;font-family:ui-monospace,monospace" placeholder="104.18.1.1&#10;172.64.155.0/24"></textarea>
    </div>
    <div style="display:flex;gap:8px;flex-wrap:wrap">
      <button class="btn btn-p" id="sc-btn-browser" onclick="runBrowserScan()"><i class="ti ti-world-search"></i> اسکن از اینترنت من (ایران)</button>
      <button class="btn btn-o" id="sc-btn-server" onclick="runServerScan()"><i class="ti ti-server-cog"></i> تست اتصال به دامنه از سرور</button>
      <button class="btn btn-o" id="sc-btn-verify" onclick="verifyCurrentRoute()"><i class="ti ti-shield-check"></i> تست زنده ترکیب فعلی (IP + SNI + Host)</button>
      <button class="btn btn-g" id="sc-btn-fastest" onclick="applyFastestIp()" style="display:none"><i class="ti ti-bolt"></i> اعمال سریع‌ترین IP روی سایت</button>
    </div>
    <div id="sc-verify-box" style="display:none;margin-top:12px"></div>
  </div>
  <details class="card" style="margin-bottom:14px">
    <summary style="cursor:pointer;font-weight:700;font-size:13px;display:flex;align-items:center;gap:8px;list-style:none">
      <i class="ti ti-cloud-code" style="color:var(--accent)"></i> پل Cloudflare Worker (برای استفاده از IP تمیز روی Railway بدون دامنه شخصی)
    </summary>
    <div style="margin-top:12px;font-size:12px;color:var(--t2);line-height:1.9">
      <p style="margin-bottom:8px">اگر دامنه‌تان <code>*.up.railway.app</code> است، کلودفلر مستقیم روی آن کار نمی‌کند. کافیست یک <b>Cloudflare Worker</b> رایگان بسازید و کد زیر را داخلش بگذارید تا دامنه‌ی <code>*.workers.dev</code> روی تمام IPهای تمیز کار کند:</p>
      <pre id="cf-worker-code" style="background:rgba(0,0,0,.3);border:1px solid var(--card-b);border-radius:10px;padding:12px;direction:ltr;text-align:left;overflow-x:auto;font-family:ui-monospace,monospace;font-size:11px;line-height:1.55;margin-bottom:10px"></pre>
      <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap">
        <button class="btn btn-sm btn-p" onclick="copyCfWorker()"><i class="ti ti-copy"></i> کپی کد Worker</button>
        <span style="font-size:11px;color:var(--t3)">سپس آدرس Worker (بدون https://) را در تنظیمات داخل فیلدهای <b>Host</b> و <b>SNI</b> بگذارید و از اسکنر IP تمیز استفاده کنید.</span>
      </div>
    </div>
  </details>
  <div class="card">
    <div class="card-title"><i class="ti ti-list-check"></i> نتایج تست</div>
    <div style="overflow-x:auto">
      <table style="width:100%;border-collapse:collapse;font-size:12px">
        <thead>
          <tr style="text-align:right;border-bottom:1px solid var(--card-b);color:var(--t3)">
            <th style="padding:8px">IP کاندید</th>
            <th style="padding:8px">اپراتور / منبع</th>
            <th style="padding:8px">پینگ</th>
            <th style="padding:8px">وضعیت</th>
            <th style="padding:8px">عملیات</th>
          </tr>
        </thead>
        <tbody id="sc-results-body">
          <tr><td colspan="5" style="padding:18px;text-align:center;color:var(--t3)">هنوز تستی اجرا نشده است</td></tr>
        </tbody>
      </table>
    </div>
  </div>
</section>
<section class="pg" id="pg-subgroups">
  <div class="topbar">
    <div><div class="tb-title"><i class="ti ti-folders"></i> گروه‌های باندل</div><div class="tb-sub">هر گروه یک صفحه پابلیک مجزا با کانال‌های خودش دارد</div></div>
    <div class="tb-right">
      <span class="badge bg-purple" id="groups-pg-cnt">۰ گروه</span>
      <button class="btn btn-pur" onclick="openModal('modal-create-sub')"><i class="ti ti-folder-plus"></i> گروه جدید</button>
    </div>
  </div>
  <div class="groups-toolbar">
    <div class="groups-search">
      <i class="ti ti-search"></i>
      <input type="text" id="groups-search-inp" placeholder="جستجو در گروه‌ها..." oninput="filterSubs(this.value)">
    </div>
  </div>
  <div class="sub-grid" id="groups-grid">
    <div class="groups-empty-v2"><div class="groups-empty-v2-icon"><i class="ti ti-folders"></i></div><div class="groups-empty-v2-title">هنوز گروهی وجود ندارد</div><div class="groups-empty-v2-sub">یک گروه جدید بسازید تا کانال‌ها را دسته‌بندی کنید</div></div>
  </div>
</section>
<section class="pg" id="pg-subscriptions">
  <div class="topbar"><div><div class="tb-title"><i class="ti ti-rss"></i> باندلسکریپشن</div><div class="tb-sub">لینک‌های اشتراک برای اپ‌های کلاینت</div></div></div>
  <div class="g2">
    <div class="card">
      <div class="card-title"><i class="ti ti-rss"></i> باندلسکریپشن تکی (هر کانال)</div>
      <p style="font-size:11.5px;color:var(--t3);line-height:1.8;margin-bottom:12px">هر کانال URL باندلسکریپشن مخصوص دارد. از کارت کانال روی آیکون <i class="ti ti-rss"></i> کلیک کنید.</p>
    </div>
    <div class="card">
      <div class="card-title"><i class="ti ti-database"></i> باندلسکریپشن کامل (ادمین)</div>
      <p style="font-size:11.5px;color:var(--t3);line-height:1.8;margin-bottom:4px">شامل تمام کانال‌های فعال.</p>
      <div class="sub-box"><span class="sub-url" id="sub-all-url">در حال دریافت...</span><div style="display:flex;gap:6px"><button class="btn btn-sm btn-g" onclick="cpSubAll()"><i class="ti ti-copy"></i></button><button class="btn btn-sm btn-g" onclick="window.open(location.protocol+'//'+location.host+'/api/export/all')"><i class="ti ti-external-link"></i></button></div></div>
      <div class="cl amber" style="margin-top:11px"><i class="ti ti-alert-triangle"></i><span>این آدرس فقط در مرورگری که به پنل وارد شده کار می‌کند (نیاز به کوکی سشن).</span></div>
    </div>
  </div>
  <div class="card">
    <div class="card-title"><i class="ti ti-folders"></i> لینک باندلسکریپشن گروه‌ها</div>
    <div id="group-list">در حال بارگذاری...</div>
  </div>
</section>
<section class="pg" id="pg-traffic">
  <div class="topbar">
    <div><div class="tb-title"><i class="ti ti-chart-area"></i> ترافیک</div><div class="tb-sub">تحلیل و مانیتورینگ مصرف پهنای باند</div></div>
    <div class="tb-right"><button class="btn btn-p btn-sm" onclick="refreshAll()"><i class="ti ti-refresh"></i> رفرش</button></div>
  </div>

  <div class="traf-hero">
    <div class="traf-main-stat">
      <div class="traf-main-label"><i class="ti ti-database"></i> کل ترافیک مصرفی</div>
      <div class="traf-main-val" id="t-traffic">—<span>MB</span></div>
      <div class="traf-trend up" id="t-trend"><i class="ti ti-trending-up"></i> <span id="t-trend-val">—</span></div>
    </div>
    <div class="traf-mini">
      <div class="traf-mini-top"><div class="traf-mini-icon"><i class="ti ti-arrow-up-right"></i></div><span class="traf-mini-label">میانگین ساعتی</span></div>
      <div><div class="traf-mini-val" id="t-avg">—</div><div class="traf-mini-sub">MB در ساعت</div></div>
    </div>
    <div class="traf-mini">
      <div class="traf-mini-top"><div class="traf-mini-icon pk"><i class="ti ti-chart-bar"></i></div><span class="traf-mini-label">پیک مصرف</span></div>
      <div><div class="traf-mini-val" id="t-peak">—</div><div class="traf-mini-sub" id="t-peak-time">بالاترین ساعت</div></div>
    </div>
    <div class="traf-mini">
      <div class="traf-mini-top"><div class="traf-mini-icon lo"><i class="ti ti-clock-hour-4"></i></div><span class="traf-mini-label">کمترین مصرف</span></div>
      <div><div class="traf-mini-val" id="t-low">—</div><div class="traf-mini-sub">MB در ساعت</div></div>
    </div>
  </div>

  <div class="traf-chart-card">
    <div class="traf-chart-head">
      <div>
        <div class="traf-chart-title"><i class="ti ti-activity"></i> روند مصرف ترافیک</div>
        <div class="traf-chart-sub">بر اساس مگابایت در هر ساعت</div>
      </div>
      <div class="traf-legend">
        <div class="traf-legend-item"><span class="traf-legend-dot" style="background:var(--accent)"></span> مصرف</div>
        <div class="traf-legend-item"><span class="traf-legend-dot" style="background:var(--amber)"></span> میانگین</div>
      </div>
    </div>
    <div class="traf-chart-body"><canvas id="ch3"></canvas></div>
  </div>
</section>
<section class="pg" id="pg-connections">
  <div class="topbar">
    <div><div class="tb-title"><i class="ti ti-plug-connected"></i> اتصالات فعال</div><div class="tb-sub">مانیتورینگ زنده‌ی آی‌پی و ترافیک هر اتصال</div></div>
    <div class="tb-right"><span class="badge bg-green" id="conns-live">—</span><button class="btn btn-p btn-sm" onclick="refreshAll()"><i class="ti ti-refresh"></i> رفرش</button></div>
  </div>

  <div class="conn-hero">
    <div class="conn-hero-tile">
      <div class="conn-hero-icon"><i class="ti ti-plug-connected"></i></div>
      <div class="conn-hero-label">اتصالات زنده</div>
      <div class="conn-hero-val" id="ch-count">—</div>
    </div>
    <div class="conn-hero-tile">
      <div class="conn-hero-icon"><i class="ti ti-transfer"></i></div>
      <div class="conn-hero-label">مجموع ترافیک لحظه‌ای</div>
      <div class="conn-hero-val" id="ch-traffic">—</div>
    </div>
    <div class="conn-hero-tile">
      <div class="conn-hero-icon"><i class="ti ti-clock"></i></div>
      <div class="conn-hero-label">میانگین مدت اتصال</div>
      <div class="conn-hero-val" id="ch-avgdur">—</div>
    </div>
    <div class="conn-hero-tile">
      <div class="conn-hero-icon"><i class="ti ti-map-pin"></i></div>
      <div class="conn-hero-label">آی‌پی‌های یکتا</div>
      <div class="conn-hero-val" id="ch-uniq">—</div>
    </div>
  </div>

  <div class="conn-toolbar">
    <div class="conn-toolbar-title"><i class="ti ti-list-details"></i> لیست اتصالات</div>
    <div class="conn-live-badge"><span class="conn-live-dot"></span> بروزرسانی خودکار هر ۵ ثانیه</div>
  </div>

  <div class="conn-grid-v2" id="conns-grid"></div>
  <div class="conn-empty-v2" id="conns-empty" style="display:none">
    <div class="conn-empty-v2-icon"><i class="ti ti-plug-off"></i></div>
    <div class="conn-empty-v2-title">هیچ اتصال فعالی نیست</div>
    <div class="conn-empty-v2-sub">به محض اتصال کلاینت‌ها، اینجا نمایش داده می‌شوند</div>
  </div>
</section>
<section class="pg" id="pg-security">
  <div class="topbar"><div><div class="tb-title"><i class="ti ti-shield-lock"></i> امنیت</div></div></div>
  <div class="g2">
    <div class="card">
      <div class="card-title"><i class="ti ti-lock"></i> رمزنگاری</div>
      <div class="sr"><span class="sr-k"><i class="ti ti-certificate"></i> TLS/HTTPS</span><span class="sr-v" style="color:var(--green-t)">● فعال (443)</span></div>
      <div class="sr"><span class="sr-k"><i class="ti ti-fingerprint"></i> Fingerprint</span><span class="sr-v">Chrome Spoof</span></div>
      <div class="sr"><span class="sr-k"><i class="ti ti-network"></i> پروتکل‌ها</span><span class="sr-v">EDGE/WS + DUPLEX Ultra</span></div>
      <div class="sr"><span class="sr-k"><i class="ti ti-key"></i> هش رمز</span><span class="sr-v">SHA-256+Salt</span></div>
      <div class="sr"><span class="sr-k"><i class="ti ti-cookie"></i> سشن</span><span class="sr-v">HttpOnly · 7 روز</span></div>
    </div>
    <div class="card">
      <div class="card-title"><i class="ti ti-shield-check"></i> کنترل دسترسی</div>
      <div class="sr"><span class="sr-k"><i class="ti ti-id-badge"></i> UUID Auth سخت‌گیرانه</span><span class="sr-v" style="color:var(--green-t)">● فعال v9</span></div>
      <div class="sr"><span class="sr-k"><i class="ti ti-toggle-right"></i> فعال/غیرفعال کانال</span><span class="sr-v" style="color:var(--green-t)">● فعال</span></div>
      <div class="sr"><span class="sr-k"><i class="ti ti-gauge"></i> سهمیه ترافیک</span><span class="sr-v" style="color:var(--green-t)">● فعال</span></div>
      <div class="sr"><span class="sr-k"><i class="ti ti-calendar-x"></i> تاریخ انقضا</span><span class="sr-v" style="color:var(--green-t)">● فعال</span></div>
      <div class="sr"><span class="sr-k"><i class="ti ti-lock"></i> رمز صفحه پابلیک باندل</span><span class="sr-v" style="color:var(--green-t)">● اختیاری · SHA-256</span></div>
    </div>
  </div>
</section>
<section class="pg" id="pg-logs">
  <div class="topbar"><div><div class="tb-title"><i class="ti ti-history"></i> لاگ فعالیت‌ها</div><div class="tb-sub">تاریخچه‌ی کامل رخدادهای پنل</div></div><div class="tb-right"><button class="btn btn-p btn-sm" onclick="loadActivity()"><i class="ti ti-refresh"></i></button></div></div>
  <div class="card"><div class="log-timeline" id="logs-list">—</div><div class="empty" id="logs-empty" style="display:none"><i class="ti ti-history-toggle"></i><p>هنوز لاگی ثبت نشده</p></div></div>
</section>
<section class="pg" id="pg-errors">
  <div class="topbar"><div><div class="tb-title"><i class="ti ti-alert-triangle"></i> خطاها</div></div><div class="tb-right"><span class="badge bg-red" id="errs-badge">۰</span><button class="btn btn-p btn-sm" onclick="refreshAll()"><i class="ti ti-refresh"></i></button></div></div>
  <div class="card"><div class="card-title"><i class="ti ti-bug"></i> لاگ خطاها</div><div id="errs-full">—</div></div>
</section>
<section class="pg" id="pg-testws">
  <div class="topbar"><div><div class="tb-title"><i class="ti ti-wifi"></i> تست WebSocket</div></div></div>
  <div class="card" style="max-width:660px">
    <div class="cl amber" style="margin-top:0;margin-bottom:12px"><i class="ti ti-alert-triangle"></i><span>فقط UUID‌های ثبت‌شده و فعال اتصال برقرار می‌کنند (این فقط تست EDGE/WS است؛ تست DUPLEX از خود کلاینت انجام می‌شود).</span></div>
    <div class="form-row" style="margin-bottom:12px">
      <div class="fg" style="flex:1"><label>UUID (باید در کانال‌ها وجود داشته باشد)</label><input class="fi" id="ws-uuid" placeholder="UUID یک کانال فعال" style="width:100%"></div>
      <button class="btn btn-p" onclick="wsConn()"><i class="ti ti-plug-connected"></i> اتصال</button>
      <button class="btn btn-d" onclick="wsDisc()"><i class="ti ti-plug-x"></i> قطع</button>
    </div>
    <div class="form-row" style="margin-bottom:12px">
      <input class="fi" id="ws-msg" placeholder="پیام تست..." style="flex:1">
      <button class="btn btn-o" onclick="wsSend()"><i class="ti ti-send"></i> ارسال</button>
    </div>
    <div style="background:rgba(0,0,0,.3);border:1px solid var(--card-b);border-radius:10px;padding:14px;height:250px;overflow-y:auto;font-family:ui-monospace,monospace;font-size:10.5px;line-height:1.9" id="ws-log">
      <p style="color:var(--t3)">منتظر اتصال...</p>
    </div>
  </div>
</section>
<section class="pg" id="pg-settings">
  <div class="topbar"><div><div class="tb-title"><i class="ti ti-settings"></i> تنظیمات</div></div></div>
  <div class="g2">
    <div class="srv-panel">
      <div class="srv-hero">
        <div class="srv-hero-icon"><i class="ti ti-server-2"></i></div>
        <div class="srv-hero-text">
          <div class="srv-hero-domain" id="set-host">—</div>
          <div class="srv-hero-sub"><span class="dot dg pulse"></span> آنلاین · Edge Runtime</div>
        </div>
      </div>
      <div class="srv-tiles">
        <div class="srv-tile"><div class="srv-tile-icon"><i class="ti ti-route"></i></div><div class="srv-tile-text"><div class="srv-tile-label">پورت پیش‌فرض</div><div class="srv-tile-val">443 (TLS) · قابل تغییر در هر کانال</div></div></div>
        <div class="srv-tile"><div class="srv-tile-icon"><i class="ti ti-versions"></i></div><div class="srv-tile-text"><div class="srv-tile-label">نسخه</div><div class="srv-tile-val">v11</div></div></div>
        <div class="srv-tile"><div class="srv-tile-icon"><i class="ti ti-brand-fastapi"></i></div><div class="srv-tile-text"><div class="srv-tile-label">فریم‌ورک</div><div class="srv-tile-val">FastAPI + Uvicorn</div></div></div>
        <div class="srv-tile"><div class="srv-tile-icon"><i class="ti ti-cloud"></i></div><div class="srv-tile-text"><div class="srv-tile-label">پلتفرم</div><div class="srv-tile-val">Cloud Edge</div></div></div>
        <div class="srv-tile" style="grid-column:1/-1"><div class="srv-tile-icon"><i class="ti ti-device-floppy"></i></div><div class="srv-tile-text"><div class="srv-tile-label">ذخیره‌سازی</div><div class="srv-tile-val">JSON File (/data)</div></div></div>
      </div>
    </div>
    <div class="pw-panel">
      <div class="pw-hero">
        <div class="pw-hero-icon"><i class="ti ti-key"></i></div>
        <div class="pw-hero-text">
          <div class="pw-hero-title">تغییر رمز عبور</div>
          <div class="pw-hero-sub">رمز قوی انتخاب کنید و آن را جایی امن نگه دارید</div>
        </div>
      </div>
      <div class="pw-body">
        <div class="pw-field">
          <label>رمز فعلی</label>
          <input class="pw-input" type="password" id="cp-cur" placeholder="رمز فعلی را وارد کنید">
          <button class="pw-eye" type="button" onclick="togglePwField('cp-cur',this)"><i class="ti ti-eye"></i></button>
        </div>
        <div class="pw-field" style="margin-bottom:6px">
          <label>رمز جدید</label>
          <input class="pw-input" type="password" id="cp-new" placeholder="حداقل ۴ کاراکتر" oninput="checkPwStrength(this.value)">
          <button class="pw-eye" type="button" onclick="togglePwField('cp-new',this)"><i class="ti ti-eye"></i></button>
        </div>
        <div class="pw-strength" id="pw-strength-bar">
          <div class="pw-strength-seg"></div><div class="pw-strength-seg"></div><div class="pw-strength-seg"></div><div class="pw-strength-seg"></div>
        </div>
        <div class="pw-strength-label" id="pw-strength-label"><i class="ti ti-shield"></i> قدرت رمز</div>
        <div class="pw-reqs">
          <span class="pw-req" id="req-len"><i class="ti ti-circle-dashed"></i> حداقل ۴ کاراکتر</span>
          <span class="pw-req" id="req-num"><i class="ti ti-circle-dashed"></i> شامل عدد</span>
          <span class="pw-req" id="req-case"><i class="ti ti-circle-dashed"></i> حروف بزرگ/کوچک</span>
        </div>
        <div class="pw-field" style="margin-bottom:18px">
          <label>تکرار رمز جدید</label>
          <input class="pw-input" type="password" id="cp-cf" placeholder="تکرار رمز جدید">
          <button class="pw-eye" type="button" onclick="togglePwField('cp-cf',this)"><i class="ti ti-eye"></i></button>
        </div>
        <button class="pw-submit" onclick="changePw()"><i class="ti ti-shield-check"></i> ذخیره رمز جدید</button>
      </div>
    </div>
  </div>
  <div class="card" style="margin-top:16px">
    <div class="card-title"><i class="ti ti-shield-bolt"></i> تنظیمات ضد فیلتر و استتار (Anti-DPI &amp; Stealth)</div>
    <div class="form-row" style="margin-bottom:12px">
      <div class="fg" style="flex:1"><label>آی‌پی تمیز / دامنه CDN پیش‌فرض</label><input class="fi" id="st-addr" placeholder="مثلاً 104.18.1.1 یا دامنه تمیز" style="width:100%;direction:ltr"></div>
      <div class="fg" style="flex:1"><label>SNI سفارشی پیش‌فرض</label><input class="fi" id="st-sni" placeholder="خالی = دامنه سرور" style="width:100%;direction:ltr"></div>
      <div class="fg" style="flex:1"><label>Host هدر پیش‌فرض</label><input class="fi" id="st-host" placeholder="خالی = دامنه سرور" style="width:100%;direction:ltr"></div>
    </div>
    <div class="form-row" style="margin-bottom:12px">
      <div class="fg" style="flex:2"><label>آدرس سایت پوششی (Reverse-Proxy Decoy URL)</label><input class="fi" id="st-decoy" placeholder="مثلاً https://example.com (خالی = صفحه استاتیک انگلیسی)" style="width:100%;direction:ltr"></div>
      <div class="fg" style="flex:1"><label>مسیر مخفی پنل مدیریت</label><input class="fi" id="st-panel" placeholder="/console" style="width:100%;direction:ltr"></div>
    </div>
    <div class="form-row" style="margin-bottom:12px">
      <div class="fg" style="flex:1"><label>پیشوند مسیر WebSocket</label><input class="fi" id="st-ws-prefix" placeholder="/api/v1/sync" style="width:100%;direction:ltr"></div>
      <div class="fg" style="flex:1"><label>پیشوند مسیر XHTTP</label><input class="fi" id="st-xhttp-prefix" placeholder="/api/v2/stream" style="width:100%;direction:ltr"></div>
      <div class="fg" style="flex:1"><label>Early Data (WS 0-RTT)</label><input class="fi" id="st-ed" type="number" min="0" max="4096" placeholder="2048" style="width:100%;direction:ltr"></div>
      <div class="fg" style="flex:1"><label>XHTTP Padding (bytes)</label><input class="fi" id="st-pad" placeholder="100-1000" style="width:100%;direction:ltr"></div>
    </div>
    <div class="form-row" style="margin-bottom:12px">
      <div class="fg" style="flex:1"><label>سقف سرعت کل سرور (Mbps · 0 = نامحدود)</label><input class="fi" id="st-global-mbps" type="number" min="0" max="1000" placeholder="25" style="width:100%;direction:ltr"></div>
      <div class="fg" style="flex:1"><label>سقف اتصالات هم‌زمان خروجی</label><input class="fi" id="st-max-conns" type="number" min="8" max="2048" placeholder="64" style="width:100%;direction:ltr"></div>
    </div>
    <div class="form-row" style="margin-bottom:12px;align-items:flex-end">
      <div class="fg" style="flex:2"><label>پروکسی خروجی پیش‌فرض (تغییر کشور / IP خروجی — SOCKS5 / HTTP)</label><input class="fi" id="st-outbound-proxy" placeholder="مثلاً socks5://user:pass@de.example.com:1080 یا http://ip:port (خالی = IP مستقیم سرور)" style="width:100%;direction:ltr"></div>
      <button class="btn btn-g" type="button" onclick="testOutboundProxy('st-outbound-proxy','st-proxy-msg')" style="height:38px"><i class="ti ti-world-check"></i> تست IP و کشور خروجی</button>
    </div>
    <div id="st-proxy-msg" style="display:none;margin-bottom:12px"></div>
    <div class="form-row" style="margin-bottom:14px;gap:18px;flex-wrap:wrap">
      <label style="display:flex;align-items:center;gap:6px;cursor:pointer;font-size:12px"><input type="checkbox" id="st-xmux"> فعال‌سازی XMUX ضد DPI</label>
      <label style="display:flex;align-items:center;gap:6px;cursor:pointer;font-size:12px"><input type="checkbox" id="st-probe" checked> دفاع فعال در برابر Active Probing</label>
      <label style="display:flex;align-items:center;gap:6px;cursor:pointer;font-size:12px"><input type="checkbox" id="st-hide-status" checked> مخفی‌سازی وضعیت عمومی (/api/status)</label>
      <label style="display:flex;align-items:center;gap:6px;cursor:pointer;font-size:12px"><input type="checkbox" id="st-legacy" checked> پشتیبانی از مسیرهای قدیمی (/rt و /du)</label>
      <label style="display:flex;align-items:center;gap:6px;cursor:pointer;font-size:12px"><input type="checkbox" id="st-paas" checked> حالت محافظت PaaS / Railway Safe Mode</label>
      <label style="display:flex;align-items:center;gap:6px;cursor:pointer;font-size:12px"><input type="checkbox" id="st-shaping" checked> شکل‌دهی طبیعی بسته‌ها (Anti-Heuristic)</label>
      <label style="display:flex;align-items:center;gap:6px;cursor:pointer;font-size:12px"><input type="checkbox" id="st-block-abuse" checked> مسدودسازی مقصدهای مشکوک/تورنت</label>
      <label style="display:flex;align-items:center;gap:6px;cursor:pointer;font-size:12px"><input type="checkbox" id="st-doh" checked> تبدیل DNS به HTTPS (DoH روی پورت 443)</label>
    </div>
    <div id="st-verify-msg" style="display:none;margin-bottom:12px"></div>
    <div style="display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap">
      <div style="display:flex;gap:8px;flex-wrap:wrap">
        <button class="btn btn-o" type="button" onclick="applyPaasPreset()"><i class="ti ti-shield-star"></i> پریست بهینه ضد بن (PaaS Safe)</button>
        <button class="btn btn-g" type="button" onclick="verifySettingsRoute()"><i class="ti ti-plug-connected"></i> تست زنده SNI / Host</button>
      </div>
      <button class="btn btn-p" onclick="saveStealth()"><i class="ti ti-device-floppy"></i> ذخیره تنظیمات ضد فیلتر</button>
    </div>
  </div>
</section>
</main>
<script>
let isDark=localStorage.getItem('edge-theme')!=='light';
function applyTheme(dark){
  document.documentElement.setAttribute('data-theme',dark?'dark':'light');
  const icon=dark?'ti-sun':'ti-moon',label=dark?'تم روشن':'تم تاریک';
  document.getElementById('theme-icon').className='ti '+icon;
  document.getElementById('theme-label').textContent=label;
  const mobI=document.getElementById('theme-mob-icon');if(mobI)mobI.className='ti '+icon;
}
function toggleTheme(){isDark=!isDark;localStorage.setItem('edge-theme',isDark?'dark':'light');applyTheme(isDark)}
applyTheme(isDark);
function toast(msg,type=''){
  const t=document.getElementById('toast');
  t.textContent=msg;t.className='toast show'+(type?' '+type:'');
  setTimeout(()=>t.classList.remove('show'),2400);
}
function fmtB(b){if(!b||b===0)return '0 B';if(b<1024)return b+' B';if(b<1024**2)return (b/1024).toFixed(1)+' KB';if(b<1024**3)return (b/1024**2).toFixed(2)+' MB';return (b/1024**3).toFixed(2)+' GB'}
function toFa(n){return String(n).replace(/\d/g,d=>'۰۱۲۳۴۵۶۷۸۹'[d])}
function esc(s){return String(s||'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
function daysLeft(exp){if(!exp)return null;return Math.ceil((new Date(exp)-Date.now())/(864e5))}
function expChip(exp,expired){
  if(expired)return '<span class="exp-chip ec-exp"><i class="ti ti-calendar-x"></i> منقضی</span>';
  if(!exp)return '<span class="exp-chip ec-inf"><i class="ti ti-infinity"></i> نامحدود</span>';
  const d=daysLeft(exp);
  if(d<=0)return '<span class="exp-chip ec-exp"><i class="ti ti-calendar-x"></i> منقضی</span>';
  if(d<=3)return `<span class="exp-chip ec-warn"><i class="ti ti-alert-triangle"></i> ${toFa(d)} روز مانده</span>`;
  return `<span class="exp-chip ec-ok"><i class="ti ti-calendar-check"></i> ${toFa(d)} روز مانده</span>`;
}
function protoBadge(p){
  const m={
    'edge-ws':['EDGE · WS','pc-ws'],
    'duplex-packet':['DUPLEX · packet-up','pc-duplex'],
    'duplex-stream':['DUPLEX · stream-up','pc-ultra'],
    'duplex-auto':['DUPLEX · auto','pc-ultra']
  };
  const v=m[p]||m['edge-ws'];
  return `<span class="proto-chip ${v[1]}">${v[0]}</span>`;
}
async function checkAuth(){try{const r=await fetch('/api/session');const d=await r.json();if(!d.authenticated)location.href='__PANEL_PATH__/login';}catch(e){location.href='__PANEL_PATH__/login'}}
async function logout(){try{await fetch('/api/session',{method:'DELETE'})}catch(e){}location.href='__PANEL_PATH__/login'}
document.getElementById('logout-btn').addEventListener('click',logout);
async function authF(url,opts={}){
  const r=await fetch(url,opts);
  if(r.status===401){location.href='__PANEL_PATH__/login';throw new Error('unauthorized')}
  return r;
}
function setQuota(val,unit,el){
  document.getElementById('nl-val').value = val===0?'':val;
  document.getElementById('nl-unit').value = unit;
  document.querySelectorAll('#quota-chips .chip').forEach(c=>c.classList.remove('active'));
  el.classList.add('active');
}
function setExpiry(days,el){
  document.getElementById('nl-exp').value = days===0?'':days;
  document.querySelectorAll('#exp-chips .chip').forEach(c=>c.classList.remove('active'));
  el.classList.add('active');
}
function selectProto(val,el){
  document.getElementById('nl-proto').value = val;
  document.querySelectorAll('.proto-card').forEach(c=>c.classList.remove('active'));
  el.classList.add('active');
}
function setIpLimit(n,el){
  document.getElementById('nl-iplimit').value = n;
  document.querySelectorAll('#iplimit-chips .chip').forEach(c=>c.classList.remove('active'));
  el.classList.add('active');
}
function setSpeedLimit(n,el){
  document.getElementById('nl-speed').value = n;
  document.getElementById('nl-speed-unit').value = 'MBIT';
  document.querySelectorAll('#speed-chips .chip').forEach(c=>c.classList.remove('active'));
  el.classList.add('active');
}
function onAlpnPresetChange(){
  const p=document.getElementById('nl-alpn-preset').value;
  const inp=document.getElementById('nl-alpn');
  if(p==='__custom__'){inp.style.display='block';inp.value='';inp.focus();}
  else{inp.style.display='none';inp.value=p;}
}
const sb=document.getElementById('sb'),overlay=document.getElementById('overlay');
function openSb(){sb.classList.add('open');overlay.classList.add('show')}
function closeSb(){sb.classList.remove('open');overlay.classList.remove('show')}
document.getElementById('open-sb').addEventListener('click',openSb);
document.getElementById('close-sb').addEventListener('click',closeSb);
overlay.addEventListener('click',closeSb);
function navTo(name){
  document.querySelectorAll('.nav-it').forEach(n=>n.classList.toggle('on',n.dataset.pg===name));
  document.querySelectorAll('.pg').forEach(p=>p.classList.toggle('on',p.id==='pg-'+name));
  const loaders={links:loadLinks,scanner:renderScannerPool,connections:loadConns,errors:loadErrs,subscriptions:loadSubsPage,subgroups:loadSubs,logs:loadActivity};
  if(loaders[name])loaders[name]();
  closeSb();window.scrollTo({top:0,behavior:'smooth'});
}
document.querySelectorAll('.nav-it').forEach(el=>el.addEventListener('click',()=>navTo(el.dataset.pg)));
function openModal(id){document.getElementById(id).classList.add('open')}
function closeModal(id){document.getElementById(id).classList.remove('open')}
let prevTraf=0,ch1,ch2,ch3;
async function fetchStats(){
  try{
    const r=await authF('/api/stats'),d=await r.json();
    document.getElementById('m-conns').textContent=d.active_connections;
    document.getElementById('conns-nb').textContent=d.active_connections;
    document.getElementById('m-traffic').innerHTML=d.total_traffic_mb.toFixed(1)+'<span class="m-unit">MB</span>';
    document.getElementById('m-alinks').textContent=d.active_links??'—';
    const totalLinks=d.links_count??d.endpoints_count??0;
    document.getElementById('m-lsub').textContent='از '+totalLinks+' کانال';
    document.getElementById('m-groups').textContent=d.groups_count??d.subs_count??'—';
    document.getElementById('errs-badge').textContent=d.total_errors+' خطا';
    document.getElementById('uptime-inline').textContent=d.uptime;
    document.getElementById('uptime-badge').textContent='Edge · '+d.uptime;
    document.getElementById('last-upd').textContent='آخرین بروزرسانی: '+new Date().toLocaleTimeString('fa-IR');
    document.getElementById('conns-live').innerHTML='<span class="dot dg pulse"></span> '+d.active_connections+' اتصال';
    document.getElementById('t-traffic').innerHTML=d.total_traffic_mb.toFixed(1)+'<span class="m-unit">MB</span>';
    const delta=d.total_traffic_mb-prevTraf,pct=Math.min(100,Math.round((delta/50)*100));
    document.getElementById('bw-pct').textContent=pct+'%';
    document.getElementById('bw-bar').style.width=pct+'%';
    prevTraf=d.total_traffic_mb;
    if(d.hourly){
      const labels=Object.keys(d.hourly).sort(),vals=labels.map(k=>+(d.hourly[k]/1024**2).toFixed(2));
      [ch1,ch3].forEach(c=>{if(!c)return;c.data.labels=labels;c.data.datasets[0].data=vals;c.update()});
      if(vals.length){const avg=vals.reduce((a,b)=>a+b,0)/vals.length,peak=Math.max(...vals);document.getElementById('t-avg').innerHTML=avg.toFixed(2)+'<span class="m-unit">MB</span>';document.getElementById('t-peak').innerHTML=peak.toFixed(2)+'<span class="m-unit">MB</span>';}
    }
    renderErrs(d.recent_errors||[]);
  }catch(e){console.error(e)}
}
function renderErrs(errs){
  const el=document.getElementById('errs-full');if(!el)return;
  if(!errs.length){el.innerHTML='<div style="color:var(--green-t);padding:10px;font-size:12px;display:flex;align-items:center;gap:5px"><i class="ti ti-circle-check"></i> هیچ خطایی نیست</div>';return}
  el.innerHTML=errs.slice().reverse().map(e=>`<div class="erow"><div class="etime"><i class="ti ti-clock"></i>${new Date(e.time).toLocaleString('fa-IR')}</div><div class="emsg">${esc(e.error)}${e.url?' — '+esc(e.url):''}</div></div>`).join('');
}
async function loadActivity(){
  try{
    const r=await authF('/api/activity'),d=await r.json();
    const logs=(d.logs||[]).slice().reverse();
    const el=document.getElementById('logs-list'),em=document.getElementById('logs-empty');
    if(!logs.length){el.innerHTML='';em.style.display='block';return}
    em.style.display='none';
    const icMap={ok:'ti-circle-check',err:'ti-circle-x',warn:'ti-alert-triangle',info:'ti-info-circle'};
    const kindFa={link:'کانال',sub:'گروه',auth:'ورود',connection:'اتصال',system:'سیستم'};
    el.innerHTML=logs.map(l=>`
      <div class="log-item">
        <div class="log-ic ${l.level}"><i class="ti ${icMap[l.level]||'ti-info-circle'}"></i></div>
        <div class="log-body">
          <div class="log-msg">${esc(l.message)}</div>
          <div class="log-time"><i class="ti ti-clock"></i> ${new Date(l.time).toLocaleString('fa-IR')} <span class="log-kind">${kindFa[l.kind]||l.kind}</span></div>
        </div>
      </div>
    `).join('');
  }catch(e){console.error(e)}
}
let allSubsList=[],allLinksList=[];
async function loadLinks(){
  try{
    const [lr,sr]=await Promise.all([authF('/api/links'),authF('/api/groups')]);
    const {links=[]}=await lr.json();
    const {groups=[]}=await sr.json();
    allSubsList=groups;allLinksList=links;
    const nlSub=document.getElementById('nl-sub');
    nlSub.innerHTML='<option value="">— بدون گروه —</option>'+groups.map(s=>`<option value="${esc(s.group_id)}">${esc(s.name)}</option>`).join('');
    document.getElementById('links-nb').textContent=links.length;
    document.getElementById('links-pg-cnt').textContent=toFa(links.length)+' کانال';
    document.getElementById('lsummary-badge').textContent=toFa(links.length);
    const grid=document.getElementById('links-grid'),empty=document.getElementById('links-empty');
    if(!links.length){grid.innerHTML='';empty.style.display='block';document.getElementById('lsummary').innerHTML='<div class="empty"><i class="ti ti-link-off"></i><p>کانالی وجود ندارد</p></div>';return}
    empty.style.display='none';
    const subMap=Object.fromEntries(groups.map(s=>[s.group_id,s.name]));
    grid.innerHTML=links.map(l=>{
  const lim=l.limit_bytes===0?'∞':fmtB(l.limit_bytes);
  const pct=l.limit_bytes===0?0:Math.min(100,l.used_bytes/l.limit_bytes*100);
  const bc=pct>90?'var(--red)':pct>70?'var(--amber)':'var(--accent)';
  const allowed=l.active&&!l.expired;
  const cardCls=!l.active?'is-off':(l.expired?'is-exp':'');
  return `<div class="cfg-card ${cardCls}">
    <div class="cfg-row">
      <span class="cfg-status-dot ${allowed?'pulse':''}"></span>
      <div class="cfg-identity">
        <div class="cfg-label">${esc(l.label)}</div>
        <div class="cfg-sub-meta">
          <span class="cfg-uuid-mini" onclick="navigator.clipboard.writeText('${l.uuid}').then(()=>toast('UUID کپی شد','ok'))" title="${l.uuid}"><i class="ti ti-fingerprint"></i> ${l.uuid.slice(0,10)}…</span>
          <span>${new Date(l.created_at).toLocaleDateString('fa-IR')}</span>
        </div>
      </div>
      <div class="cfg-divider-v"></div>
      <div class="cfg-usage-col">
        <div class="ubar"><div class="ubar-f" style="width:${pct}%;background:${bc}"></div></div>
        <div class="utxt"><span>${fmtB(l.used_bytes)}</span><span>از ${lim}</span></div>
      </div>
      <div class="cfg-divider-v"></div>
      <div class="cfg-exp-col">${expChip(l.expires_at,l.expired)}</div>
      <div class="cfg-divider-v"></div>
      <div class="cfg-badges-col">
        ${protoBadge(l.transport)}
        <span class="cfg-sub-tag" title="پورت اتصال"><i class="ti ti-route"></i> :${l.port||443}</span>
        <span class="cfg-sub-tag" title="Fingerprint"><i class="ti ti-fingerprint"></i> ${esc(l.tls_profile||'chrome')}</span>
        <span class="cfg-sub-tag" title="آی‌پی‌های متصل / محدودیت"><i class="ti ti-users"></i> ${l.connected_ips||0}${l.ip_limit?('/'+l.ip_limit):' (∞)'}</span>
        <span class="cfg-sub-tag" title="محدودیت سرعت"><i class="ti ti-gauge"></i> ${l.rate_limit_bytes?((l.rate_limit_bytes*8/1024/1024).toFixed(1)+' Mbps'):'نامحدود'}</span>
        ${l.outbound_proxy?`<span class="cfg-sub-tag" title="پروکسی خروجی اختصاصی"><i class="ti ti-world-pin"></i> خروجی سفارشی</span>`:''}
        ${l.group_id&&allSubsList.find(s=>s.group_id===l.group_id)?`<span class="cfg-sub-tag"><i class="ti ti-folder"></i> ${esc(allSubsList.find(s=>s.group_id===l.group_id).name)}</span>`:''}
      </div>
      <div class="cfg-divider-v"></div>
      <div class="cfg-actions">
        <button class="tog${allowed?' on':''}" onclick="toggleActive('${l.uuid}',${!l.active})" title="فعال/غیرفعال"></button>
        <button class="btn btn-sm btn-g btn-icon" onclick="navigator.clipboard.writeText('${esc(l.share_uri)}').then(()=>toast('لینک کپی شد','ok'))" title="کپی لینک"><i class="ti ti-copy"></i></button>
        <button class="btn btn-sm btn-g btn-icon" onclick="navigator.clipboard.writeText('${esc(l.feed_url)}').then(()=>toast('Sub کپی شد','ok'))" title="Sub URL"><i class="ti ti-rss"></i></button>
        <button class="btn btn-sm btn-g btn-icon" onclick="showQR('${esc(l.share_uri)}')" title="QR"><i class="ti ti-qrcode"></i></button>
        <button class="btn btn-sm btn-amber btn-icon" onclick="openEditLink('${l.uuid}')" title="ویرایش"><i class="ti ti-edit"></i></button>
        <button class="btn btn-sm btn-g btn-icon" onclick="resetUsage('${l.uuid}')" title="ریست مصرف"><i class="ti ti-rotate"></i></button>
        <button class="btn btn-sm btn-d btn-icon" onclick="deleteLink('${l.uuid}')" title="حذف"><i class="ti ti-trash"></i></button>
      </div>
    </div>
  </div>`;
}).join('');
    document.getElementById('lsummary').innerHTML=links.slice(0,6).map(l=>`<div class="sr"><span class="sr-k" style="gap:5px"><i class="ti ${l.expired?'ti-calendar-x':l.active?'ti-circle-check':'ti-circle-x'}" style="color:${l.expired?'var(--amber)':l.active?'var(--green)':'var(--red)'}"></i>${esc(l.label)}</span><span class="sr-v" style="font-size:10px">${fmtB(l.used_bytes)} / ${l.limit_bytes===0?'∞':fmtB(l.limit_bytes)}</span></div>`).join('');
  }catch(e){console.error(e)}
}
async function createLink(){
  const label=document.getElementById('nl-label').value.trim()||'کانال جدید';
  const val=document.getElementById('nl-val').value;
  const unit=document.getElementById('nl-unit').value;
  const exp=document.getElementById('nl-exp').value;
  const note=document.getElementById('nl-note').value.trim();
  const group_id=document.getElementById('nl-sub').value||null;
  const transport=document.getElementById('nl-proto').value||'duplex-auto';
  const tls_profile=document.getElementById('nl-fp').value||'chrome';
  const alpn=document.getElementById('nl-alpn').value.trim();
  const address=document.getElementById('nl-addr').value.trim();
  const sni=document.getElementById('nl-sni').value.trim();
  const host=document.getElementById('nl-host').value.trim();
  const outbound_proxy=document.getElementById('nl-outbound-proxy').value.trim();
  const port=Number(document.getElementById('nl-port').value)||443;
  const ip_limit=Number(document.getElementById('nl-iplimit').value)||0;
  const rate_limit_value=Number(document.getElementById('nl-speed').value)||0;
  const rate_limit_unit=document.getElementById('nl-speed-unit').value;
  try{
    const r=await authF('/api/links',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({label,limit_value:val||0,limit_unit:unit,expires_days:exp||0,note,group_id,transport,tls_profile,alpn,address,sni,host,outbound_proxy,port,ip_limit,rate_limit_value,rate_limit_unit})});
    if(!r.ok)throw new Error('failed');
    ['nl-label','nl-val','nl-exp','nl-note','nl-alpn','nl-addr','nl-sni','nl-host','nl-outbound-proxy'].forEach(id=>document.getElementById(id).value='');
    document.getElementById('nl-port').value='443';
    document.getElementById('nl-iplimit').value='0';
    document.getElementById('nl-speed').value='0';
    document.getElementById('nl-alpn-preset').value='';
    document.getElementById('nl-alpn').style.display='none';
    toast('کانال ساخته شد ✓','ok');loadLinks();
  }catch(e){toast('خطا در ساخت','err')}
}
function openEditLink(uuid){
  const l=allLinksList.find(x=>x.uuid===uuid);
  if(!l)return;
  document.getElementById('el-uuid').value=uuid;
  document.getElementById('el-label').value=l.label;
  document.getElementById('el-note').value=l.note||'';
  if(l.limit_bytes===0){document.getElementById('el-val').value='';document.getElementById('el-unit').value='GB';}
  else{document.getElementById('el-val').value=(l.limit_bytes/1024/1024).toFixed(0);document.getElementById('el-unit').value='MB';}
  document.getElementById('el-exp').value='';
  document.getElementById('el-fp').value=l.tls_profile||'chrome';
  document.getElementById('el-alpn').value=l.alpn||'';
  document.getElementById('el-addr').value=l.address||'';
  document.getElementById('el-sni').value=l.sni||'';
  document.getElementById('el-host').value=l.host||'';
  document.getElementById('el-outbound-proxy').value=l.outbound_proxy||'';
  document.getElementById('el-port').value=l.port||443;
  document.getElementById('el-iplimit').value=l.ip_limit||0;
  if(!l.rate_limit_bytes){document.getElementById('el-speed').value='0';document.getElementById('el-speed-unit').value='MBIT';}
  else{document.getElementById('el-speed').value=(l.rate_limit_bytes*8/1024/1024).toFixed(2);document.getElementById('el-speed-unit').value='MBIT';}
  openModal('modal-edit-link');
}
async function saveEditLink(){
  const uuid=document.getElementById('el-uuid').value;
  const label=document.getElementById('el-label').value.trim();
  const note=document.getElementById('el-note').value.trim();
  const val=document.getElementById('el-val').value;
  const unit=document.getElementById('el-unit').value;
  const exp=document.getElementById('el-exp').value;
  const tls_profile=document.getElementById('el-fp').value||'chrome';
  const alpn=document.getElementById('el-alpn').value.trim();
  const address=document.getElementById('el-addr').value.trim();
  const sni=document.getElementById('el-sni').value.trim();
  const host=document.getElementById('el-host').value.trim();
  const outbound_proxy=document.getElementById('el-outbound-proxy').value.trim();
  const port=Number(document.getElementById('el-port').value)||443;
  const ip_limit=Number(document.getElementById('el-iplimit').value)||0;
  const rate_limit_value=Number(document.getElementById('el-speed').value)||0;
  const rate_limit_unit=document.getElementById('el-speed-unit').value;
  const body={label,note,limit_value:val||0,limit_unit:unit,tls_profile,alpn,address,sni,host,outbound_proxy,port,ip_limit,rate_limit_value,rate_limit_unit};
  if(exp&&Number(exp)>0)body.expires_days=Number(exp);
  try{
    const r=await authF('/api/links/'+uuid,{method:'PATCH',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
    if(!r.ok)throw new Error();
    closeModal('modal-edit-link');
    toast('کانال ویرایش شد ✓','ok');loadLinks();
  }catch(e){toast('خطا در ویرایش','err')}
}
async function toggleActive(uuid,newState){
  try{const r=await authF('/api/links/'+uuid,{method:'PATCH',headers:{'Content-Type':'application/json'},body:JSON.stringify({active:newState})});if(!r.ok)throw new Error();toast(newState?'فعال شد ✓':'غیرفعال شد','ok');loadLinks();}catch(e){toast('خطا','err')}
}
async function resetUsage(uuid){
  try{const r=await authF('/api/links/'+uuid,{method:'PATCH',headers:{'Content-Type':'application/json'},body:JSON.stringify({reset_usage:true})});if(!r.ok)throw new Error();toast('مصرف ریست شد ✓','ok');loadLinks();}catch(e){toast('خطا','err')}
}
async function deleteLink(uuid){
  if(!confirm('حذف این کانال؟'))return;
  try{const r=await authF('/api/links/'+uuid,{method:'DELETE'});if(!r.ok)throw new Error();toast('حذف شد ✓','ok');loadLinks();}catch(e){toast('خطا','err')}
}
function showQR(link){window.open('https://api.qrserver.com/v1/create-qr-code/?size=300x300&data='+encodeURIComponent(link),'_blank')}
let allSubsRaw=[];
async function loadSubs(){
  try{
    const r=await authF('/api/groups'),d=await r.json();
    const groups=d.groups||[];
    allSubsRaw=groups;
    document.getElementById('groups-nb').textContent=groups.length;
    document.getElementById('groups-pg-cnt').textContent=toFa(groups.length)+' گروه';
    renderSubsGrid(groups);
  }catch(e){console.error(e)}
}
function renderSubsGrid(groups){
  const grid=document.getElementById('groups-grid');
  if(!groups.length){
    grid.innerHTML='<div class="groups-empty-v2"><div class="groups-empty-v2-icon"><i class="ti ti-folders"></i></div><div class="groups-empty-v2-title">هنوز گروهی وجود ندارد</div><div class="groups-empty-v2-sub">یک گروه جدید بسازید تا کانال‌ها را دسته‌بندی کنید</div></div>';
    return;
  }
  grid.innerHTML=groups.map(s=>`
    <div class="sub-card">
      <div class="sub-card-top">
        <div class="sub-card-head-v2">
          <div class="sub-card-icon"><i class="ti ti-folder"></i></div>
          <div class="sub-card-titles">
            <div class="sub-card-name-v2">${esc(s.name)}</div>
            ${s.desc?`<div class="sub-card-desc-v2">${esc(s.desc)}</div>`:'<div class="sub-card-desc-v2" style="opacity:.5">بدون توضیحات</div>'}
          </div>
          <div class="sub-card-lock-badge ${s.has_password?'locked':'open'}" title="${s.has_password?'رمزدار':'پابلیک'}">
            <i class="ti ${s.has_password?'ti-lock':'ti-lock-open'}"></i>
          </div>
        </div>
        <div class="sub-card-stats">
          <div class="sub-card-stat"><div class="sub-card-stat-val">${toFa(s.endpoints_count)}</div><div class="sub-card-stat-label">کانال</div></div>
          <div class="sub-card-stat"><div class="sub-card-stat-val" style="color:var(--green-t)">${toFa(s.active_count)}</div><div class="sub-card-stat-label">فعال</div></div>
          <div class="sub-card-stat"><div class="sub-card-stat-val" style="font-size:12px">${esc(s.total_used_fmt)}</div><div class="sub-card-stat-label">مصرف</div></div>
        </div>
      </div>
      <div class="sub-card-url-row">
        <span class="sub-card-url-text">${esc(s.public_url)}</span>
        <button class="sub-card-url-copy" onclick="navigator.clipboard.writeText('${esc(s.public_url)}').then(()=>toast('لینک پابلیک کپی شد','ok'))" title="کپی"><i class="ti ti-copy"></i></button>
        <button class="sub-card-url-copy" onclick="window.open('${esc(s.public_url)}','_blank')" title="باز کردن"><i class="ti ti-external-link"></i></button>
      </div>
      <div class="sub-card-bottom">
        <button class="btn btn-sm btn-g" onclick="openSubLinks('${esc(s.group_id)}','${esc(s.name)}')"><i class="ti ti-link-plus"></i> کانال‌ها</button>
        <button class="btn btn-sm btn-o" onclick="navigator.clipboard.writeText('${esc(s.feed_url)}').then(()=>toast('لینک باندل کپی شد','ok'))"><i class="ti ti-rss"></i> باندل</button>
        <button class="btn btn-sm btn-g btn-icon" onclick="showQR('${esc(s.feed_url)}')" title="QR"><i class="ti ti-qrcode"></i></button>
        <button class="btn btn-sm btn-d btn-icon" onclick="deleteSub('${esc(s.group_id)}')" title="حذف"><i class="ti ti-trash"></i></button>
      </div>
    </div>
  `).join('');
}
function filterSubs(q){
  q=q.trim().toLowerCase();
  if(!q){renderSubsGrid(allSubsRaw);return}
  renderSubsGrid(allSubsRaw.filter(s=>s.name.toLowerCase().includes(q)||(s.desc||'').toLowerCase().includes(q)));
}
async function createSub(){
  const name=document.getElementById('ns-name').value.trim()||'گروه جدید';
  const desc=document.getElementById('ns-desc').value.trim();
  const pw=document.getElementById('ns-pw').value;
  try{
    const r=await authF('/api/groups',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name,desc,password:pw})});
    if(!r.ok)throw new Error('failed');
    ['ns-name','ns-desc','ns-pw'].forEach(id=>document.getElementById(id).value='');
    closeModal('modal-create-sub');
    toast('گروه ساخته شد ✓','ok');loadSubs();
  }catch(e){toast('خطا در ساخت گروه','err')}
}
async function deleteSub(group_id){
  if(!confirm('حذف این گروه؟ کانال‌ها حذف نمی‌شوند.'))return;
  try{const r=await authF('/api/groups/'+group_id,{method:'DELETE'});if(!r.ok)throw new Error();toast('گروه حذف شد ✓','ok');loadSubs();loadLinks();}catch(e){toast('خطا','err')}
}
let lmodalLinks=[],lmodalInSub=new Set();
async function openSubLinks(group_id,name){
  currentSubId=group_id;
  document.getElementById('modal-sub-name').textContent=name;
  document.getElementById('modal-links-body').innerHTML='<div style="color:var(--t3);font-size:12px;padding:20px;text-align:center"><i class="ti ti-loader-2" style="animation:spin 1s linear infinite;font-size:20px"></i></div>';
  document.getElementById('lmodal-search-inp').value='';
  openModal('modal-links');
  try{
    const [lr,sr]=await Promise.all([authF('/api/links'),authF('/api/groups')]);
    const {links=[]}=await lr.json();
    const {groups=[]}=await sr.json();
    const thisSub=groups.find(s=>s.group_id===group_id);
    lmodalInSub=new Set(thisSub?.endpoint_ids||[]);
    lmodalLinks=links;
    renderLmodalList(links);
  }catch(e){toast('خطا در بارگذاری','err')}
}
function renderLmodalList(links){
  const body=document.getElementById('modal-links-body');
  if(!links.length){body.innerHTML='<div class="empty" style="padding:30px"><i class="ti ti-link-off"></i><p>هنوز کانالی وجود ندارد</p></div>';updateLmodalCount();return}
  body.innerHTML=links.map(l=>{
    const checked=lmodalInSub.has(l.uuid);
    const on=l.active&&!l.expired;
    return `<div class="lrow-v2 ${checked?'checked':''}" data-uuid="${l.uuid}" data-name="${esc(l.label).toLowerCase()}" onclick="toggleLrow('${l.uuid}',this)">
      <div class="lrow-v2-check"><i class="ti ti-check"></i></div>
      <div class="lrow-v2-avatar"><i class="ti ti-key"></i></div>
      <div class="lrow-v2-info">
        <div class="lrow-v2-name">${esc(l.label)}</div>
        <div class="lrow-v2-meta"><i class="ti ti-database" style="font-size:10px"></i> ${fmtB(l.used_bytes)}</div>
      </div>
      <span class="lrow-v2-status ${on?'on':'off'}">${on?'فعال':'غیرفعال'}</span>
    </div>`;
  }).join('');
  updateLmodalCount();
}
function toggleLrow(uuid,el){
  if(lmodalInSub.has(uuid)){lmodalInSub.delete(uuid);el.classList.remove('checked')}
  else{lmodalInSub.add(uuid);el.classList.add('checked')}
  updateLmodalCount();
}
function lmodalSelectAll(state){
  lmodalLinks.forEach(l=>{if(state)lmodalInSub.add(l.uuid);else lmodalInSub.delete(l.uuid)});
  renderLmodalList(lmodalLinks);
}
function updateLmodalCount(){
  const el=document.getElementById('lmodal-count');
  if(el)el.textContent=toFa(lmodalInSub.size)+' انتخاب شده';
}
function filterLmodal(q){
  q=q.trim().toLowerCase();
  document.querySelectorAll('#modal-links-body .lrow-v2').forEach(row=>{
    row.style.display = !q || row.dataset.name.includes(q) ? '' : 'none';
  });
}
async function saveSubLinks(){
  if(!currentSubId)return;
  const endpoint_ids=[...lmodalInSub];
  try{
    const r=await authF('/api/groups/'+currentSubId,{method:'PATCH',headers:{'Content-Type':'application/json'},body:JSON.stringify({endpoint_ids})});
    if(!r.ok)throw new Error();
    await Promise.all(lmodalLinks.map(l=>
      authF('/api/links/'+l.uuid,{method:'PATCH',headers:{'Content-Type':'application/json'},body:JSON.stringify({group_id:lmodalInSub.has(l.uuid)?currentSubId:null})})
    ));
    closeModal('modal-links');
    toast('کانال‌های گروه ذخیره شدند ✓','ok');
    loadSubs();loadLinks();
  }catch(e){toast('خطا در ذخیره','err')}
}
async function loadSubsPage(){
  document.getElementById('sub-all-url').textContent=location.protocol+'//'+location.host+'/api/export/all';
  try{
    const r=await authF('/api/groups'),d=await r.json();
    const groups=d.groups||[];
    const el=document.getElementById('group-list');
    if(!groups.length){el.innerHTML='<div class="empty"><i class="ti ti-rss-off"></i><p>هنوز گروهی ندارید</p></div>';return}
    el.innerHTML=groups.map(s=>`
      <div style="padding:13px 15px;background:var(--accent-d);border:1px solid var(--card-b);border-radius:10px;margin-bottom:8px;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap">
        <div>
          <div style="font-weight:700;font-size:13px;margin-bottom:3px">${esc(s.name)}</div>
          <div style="font-family:ui-monospace,monospace;font-size:10px;color:#A78BFA">${esc(s.feed_url)}</div>
          <div style="font-size:10px;color:var(--t3);margin-top:3px">${toFa(s.endpoints_count)} کانال · ${esc(s.total_used_fmt)} مصرف ${s.has_password?'· 🔒 رمزدار':''}</div>
        </div>
        <div style="display:flex;gap:5px;flex-wrap:wrap">
          <button class="btn btn-sm btn-pur" onclick="navigator.clipboard.writeText('${esc(s.feed_url)}').then(()=>toast('کپی شد','ok'))"><i class="ti ti-copy"></i> باندل</button>
          <button class="btn btn-sm btn-pur" onclick="navigator.clipboard.writeText('${esc(s.public_url)}').then(()=>toast('کپی شد','ok'))"><i class="ti ti-globe"></i> پابلیک</button>
          <button class="btn btn-sm btn-g" onclick="showQR('${esc(s.feed_url)}')"><i class="ti ti-qrcode"></i></button>
        </div>
      </div>
    `).join('');
  }catch(e){}
}
function cpSubAll(){navigator.clipboard.writeText(location.protocol+'//'+location.host+'/api/export/all').then(()=>toast('کپی شد ✓','ok'))}
function parseBytesFmt(s){
  if(!s)return 0;
  const m=String(s).match(/([\d.]+)\s*([A-Za-z]+)/);
  if(!m)return 0;
  const n=parseFloat(m[1]),u=m[2].toUpperCase();
  const mult={B:1,KB:1024,MB:1024**2,GB:1024**3,TB:1024**4};
  return n*(mult[u]||1);
}
async function loadConns(){
  try{
    const r=await authF('/api/connections'),d=await r.json();
    const grid=document.getElementById('conns-grid'),ce=document.getElementById('conns-empty');
    document.getElementById('conns-live').innerHTML='<span class="dot dg pulse"></span> '+d.count+' اتصال';
    document.getElementById('ch-count').textContent=toFa(d.count);
    const conns=d.connections||[];
    if(!d.count){
      grid.innerHTML='';ce.style.display='block';
      document.getElementById('ch-traffic').textContent='—';
      document.getElementById('ch-avgdur').textContent='—';
      document.getElementById('ch-uniq').textContent='—';
      return;
    }
    ce.style.display='none';
    const totalBytes=conns.reduce((s,c)=>s+parseBytesFmt(c.bytes_fmt),0);
    document.getElementById('ch-traffic').textContent=fmtB(totalBytes);
    const uniqIps=new Set(conns.map(c=>c.ip)).size;
    document.getElementById('ch-uniq').textContent=toFa(uniqIps);
    const durs=conns.map(c=>c.connected_at?Math.max(0,Math.floor((Date.now()-new Date(c.connected_at).getTime())/1000)):0);
    const avgSec=durs.length?Math.floor(durs.reduce((a,b)=>a+b,0)/durs.length):0;
    document.getElementById('ch-avgdur').textContent=avgSec<60?avgSec+' ث':avgSec<3600?Math.floor(avgSec/60)+' د':Math.floor(avgSec/3600)+' س';
    const maxDur=Math.max(...durs,1);
    grid.innerHTML=conns.map(c=>{
      const secs=c.connected_at?Math.max(0,Math.floor((Date.now()-new Date(c.connected_at).getTime())/1000)):0;
      const dur=secs<60?secs+' ثانیه':secs<3600?Math.floor(secs/60)+' دقیقه':Math.floor(secs/3600)+' ساعت';
      const durPct=Math.min(100,Math.round((secs/maxDur)*100));
      const protoVal=c.transport==='edge-ws'?'edge-ws':(c.transport||'').replace('duplex-','duplex-');
      return `<div class="conn-card-v2">
        <div class="conn-card-v2-glow"></div>
        <div class="conn-card-v2-top">
          <div class="conn-avatar"><i class="ti ti-device-desktop"></i></div>
          <div class="conn-card-v2-id">
            <div class="conn-ip-v2">${esc(c.ip)}
              <button class="conn-ip-copy" onclick="navigator.clipboard.writeText('${esc(c.ip)}').then(()=>toast('IP کپی شد','ok'))" title="کپی IP"><i class="ti ti-copy"></i></button>
            </div>
            <div class="conn-label-v2">${esc(c.label)}</div>
          </div>
          <span class="conn-status-pill"><span class="dot dg pulse"></span> زنده</span>
        </div>
        <div class="conn-card-v2-divider"></div>
        <div class="conn-card-v2-body">
          <div class="conn-proto-row">${protoBadge(protoVal)}</div>
          <div class="conn-stat-row">
            <div class="conn-stat-box">
              <div class="conn-stat-icon"><i class="ti ti-transfer"></i></div>
              <div>
                <div class="conn-stat-text-label">ترافیک</div>
                <div class="conn-stat-text-val">${esc(c.bytes_fmt)}</div>
              </div>
            </div>
            <div class="conn-stat-box">
              <div class="conn-stat-icon time"><i class="ti ti-clock"></i></div>
              <div>
                <div class="conn-stat-text-label">مدت اتصال</div>
                <div class="conn-stat-text-val">${dur}</div>
              </div>
            </div>
          </div>
          <div class="conn-duration-track"><div class="conn-duration-fill" style="width:${durPct}%"></div></div>
        </div>
      </div>`;
    }).join('');
  }catch(e){console.error(e)}
}
async function loadErrs(){try{const r=await authF('/api/stats'),d=await r.json();renderErrs(d.recent_errors||[]);}catch(e){}}
async function fetchDefaultUri(){
  try{const r=await authF('/api/links'),d=await r.json();const links=d.links||[];const def=links.find(l=>l.limit_bytes===0&&l.active&&!l.expired)||links.find(l=>l.active&&!l.expired)||links[0];document.getElementById('edge-main').textContent=def?def.share_uri:'هنوز کانالی وجود ندارد';}catch(e){}
}
function cpText(id){navigator.clipboard.writeText(document.getElementById(id).textContent).then(()=>toast('کپی شد ✓','ok'))}
function qrFor(id){showQR(document.getElementById(id).textContent)}
function refreshAll(){fetchStats();fetchDefaultUri();loadLinks();if(document.getElementById('pg-subgroups').classList.contains('on'))loadSubs();if(document.getElementById('pg-subscriptions').classList.contains('on'))loadSubsPage();if(document.getElementById('pg-connections').classList.contains('on'))loadConns();if(document.getElementById('pg-logs').classList.contains('on'))loadActivity();toast('رفرش شد','ok')}
async function changePw(){
  const cur=document.getElementById('cp-cur').value,nw=document.getElementById('cp-new').value,cf=document.getElementById('cp-cf').value;
  if(!cur||!nw||!cf){toast('همه فیلدها را پر کنید','err');return}
  if(nw.length<4){toast('حداقل ۴ کاراکتر','err');return}
  if(nw!==cf){toast('تکرار رمز اشتباه','err');return}
  try{
    const r=await authF('/api/account/password',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({current_password:cur,new_password:nw})});
    const d=await r.json().catch(()=>({}));
    if(!r.ok)throw new Error(d.detail||'خطا');
    toast('رمز تغییر کرد ✓','ok');
    ['cp-cur','cp-new','cp-cf'].forEach(id=>document.getElementById(id).value='');
  }catch(e){toast('✗ '+e.message,'err')}
}
function togglePwField(id,btn){
  const inp=document.getElementById(id);
  const icon=btn.querySelector('i');
  const toText=inp.type==='password';
  inp.type=toText?'text':'password';
  icon.className='ti '+(toText?'ti-eye-off':'ti-eye');
}
function checkPwStrength(val){
  const segs=document.querySelectorAll('#pw-strength-bar .pw-strength-seg');
  const label=document.getElementById('pw-strength-label');
  const reqLen=document.getElementById('req-len'),reqNum=document.getElementById('req-num'),reqCase=document.getElementById('req-case');
  const hasLen=val.length>=4,hasNum=/\d/.test(val),hasCase=/[a-z]/.test(val)&&/[A-Z]/.test(val),hasLong=val.length>=8;
  reqLen.classList.toggle('met',hasLen);
  reqNum.classList.toggle('met',hasNum);
  reqCase.classList.toggle('met',hasCase);
  let score=0;if(hasLen)score++;if(hasNum)score++;if(hasCase)score++;if(hasLong)score++;
  const colors=['#EF4444','#F59E0B','#3B82F6','#10B981'],labels=['خیلی ضعیف','ضعیف','متوسط','قوی'];
  segs.forEach((s,i)=>{s.style.background=i<score?colors[Math.max(0,score-1)]:'rgba(100,116,139,.2)'});
  if(val.length===0){label.innerHTML='<i class="ti ti-shield"></i> قدرت رمز';return}
  label.innerHTML=`<i class="ti ti-shield-check" style="color:${colors[Math.max(0,score-1)]}"></i> ${labels[Math.max(0,score-1)]}`;
}
function makeGradient(ctx,color1,color2){
  const g=ctx.createLinearGradient(0,0,0,260);
  g.addColorStop(0,color1);g.addColorStop(1,color2);
  return g;
}
function initCharts(){
  const c1=document.getElementById('ch1').getContext('2d');
  const grad1=makeGradient(c1,'rgba(59,130,246,.38)','rgba(59,130,246,0)');
  const opts={
    responsive:true,maintainAspectRatio:false,
    interaction:{mode:'index',intersect:false},
    plugins:{
      legend:{display:false},
      tooltip:{
        backgroundColor:'rgba(13,27,46,.96)',borderColor:'rgba(59,130,246,.3)',borderWidth:1,
        titleColor:'#E8F4FF',bodyColor:'#7BAED4',padding:11,cornerRadius:10,displayColors:false,
        titleFont:{family:'Vazirmatn',size:11,weight:'700'},bodyFont:{family:'Vazirmatn',size:11},
        callbacks:{label:v=>`${v.parsed.y.toFixed(2)} مگابایت`}
      }
    },
    scales:{
      x:{grid:{display:false},border:{display:false},ticks:{color:'#3D6B8E',font:{size:9,family:'Vazirmatn'}}},
      y:{grid:{color:'rgba(59,130,246,.06)'},border:{display:false},ticks:{color:'#3D6B8E',font:{size:9,family:'Vazirmatn'},callback:v=>v+' MB'}}
    },
    elements:{line:{capBezierPoints:true}}
  };
  const ds1={label:'MB',data:[],borderColor:'#3B82F6',backgroundColor:grad1,fill:true,tension:.42,pointRadius:0,pointHoverRadius:6,pointHoverBackgroundColor:'#3B82F6',pointHoverBorderColor:'#fff',pointHoverBorderWidth:2,borderWidth:2.5};
  ch1=new Chart(document.getElementById('ch1'),{type:'line',data:{labels:[],datasets:[ds1]},options:opts});

  function makeGradientV2(ctx,c1,c2,c3){
    const g=ctx.createLinearGradient(0,0,0,320);
    g.addColorStop(0,c1);g.addColorStop(.6,c2);g.addColorStop(1,c3);
    return g;
  }
  const c3ctx=document.getElementById('ch3').getContext('2d');
  const gradFill3=makeGradientV2(c3ctx,'rgba(59,130,246,.45)','rgba(59,130,246,.08)','rgba(59,130,246,0)');
  ch3=new Chart(document.getElementById('ch3'),{
    type:'line',
    data:{labels:[],datasets:[
      {label:'مصرف',data:[],borderColor:'#3B82F6',backgroundColor:gradFill3,fill:true,tension:.45,pointRadius:0,pointHoverRadius:7,pointHoverBackgroundColor:'#fff',pointHoverBorderColor:'#3B82F6',pointHoverBorderWidth:3,borderWidth:3,order:2},
      {label:'میانگین',data:[],borderColor:'#F59E0B',borderDash:[6,5],borderWidth:1.6,pointRadius:0,fill:false,tension:0,order:1}
    ]},
    options:{
      responsive:true,maintainAspectRatio:false,
      interaction:{mode:'index',intersect:false},
      plugins:{
        legend:{display:false},
        tooltip:{
          backgroundColor:'rgba(13,27,46,.97)',borderColor:'rgba(59,130,246,.35)',borderWidth:1,
          titleColor:'#E8F4FF',bodyColor:'#9DC3E8',padding:13,cornerRadius:12,displayColors:true,boxPadding:4,
          titleFont:{family:'Vazirmatn',size:11.5,weight:'700'},bodyFont:{family:'Vazirmatn',size:11},
          callbacks:{label:v=>` ${v.dataset.label}: ${v.parsed.y.toFixed(2)} MB`}
        }
      },
      scales:{
        x:{grid:{display:false},border:{display:false},ticks:{color:'#3D6B8E',font:{size:9.5,family:'Vazirmatn'},maxRotation:0}},
        y:{grid:{color:'rgba(59,130,246,.05)'},border:{display:false},ticks:{color:'#3D6B8E',font:{size:9.5,family:'Vazirmatn'},callback:v=>v+' MB'}}
      }
    }
  });

  ch2=new Chart(document.getElementById('ch2'),{
    type:'doughnut',
    data:{labels:['EDGE/WS','DUPLEX Ultra','Stream'],datasets:[{
      data:[55,35,10],
      backgroundColor:['#3B82F6','#10B981','#8B5CF6'],
      borderColor:getComputedStyle(document.documentElement).getPropertyValue('--card')||'#0d1b2e',
      borderWidth:4,hoverOffset:10,borderRadius:6,spacing:3
    }]},
    options:{
      responsive:true,maintainAspectRatio:false,cutout:'72%',
      plugins:{
        legend:{position:'bottom',labels:{color:'var(--t2)',font:{size:10,family:'Vazirmatn'},padding:12,usePointStyle:true,pointStyle:'circle'}},
        tooltip:{backgroundColor:'rgba(13,27,46,.96)',borderColor:'rgba(59,130,246,.3)',borderWidth:1,padding:10,cornerRadius:10,bodyFont:{family:'Vazirmatn'},titleFont:{family:'Vazirmatn'}}
      }
    }
  });
}
let ws;
window._wsPrefix='/api/v1/sync';
window._stealthState={};
window._scanResults=[];
window._poolHealth={};
function _poolCandidateList(){
  const s=window._stealthState||{};
  const list=[...(s.clean_ips||[])];
  const def=(s.default_address||'').trim();
  if(def&&!list.includes(def))list.unshift(def);
  return list;
}
function renderScannerPool(){
  const s=window._stealthState||{};
  const wh=document.getElementById('proto-worker-hint');
  if(wh){
    const dh=(s.default_host||'').toLowerCase(),ds=(s.default_sni||'').toLowerCase();
    wh.style.display=(dh.endsWith('.workers.dev')||ds.endsWith('.workers.dev'))?'flex':'none';
  }
  const act=document.getElementById('sc-active-ip');
  if(act)act.textContent=s.default_address||'دامنه پیش‌فرض سرور';
  const chk=document.getElementById('sc-multi-sub');
  if(chk)chk.checked=!!s.multi_ip_sub;
  const wrap=document.getElementById('sc-pool-chips');
  if(!wrap)return;
  const pool=s.clean_ips||[];
  const fastBtn=document.getElementById('sc-btn-pool-fastest');
  const pruneBtn=document.getElementById('sc-btn-pool-prune');
  if(!pool.length){
    wrap.innerHTML='<span style="font-size:11.5px;color:var(--t3)">استخر خالی است — از نتایج اسکن دکمه‌ی «+ استخر» را بزنید.</span>';
    if(fastBtn)fastBtn.style.display='none';
    if(pruneBtn)pruneBtn.style.display='none';
    return;
  }
  const activeAddr=(s.default_address||'').trim();
  let hasOk=false,hasDead=false;
  wrap.innerHTML=pool.map(ip=>{
    const h=window._poolHealth[ip];
    let st='';
    if(h){
      if(h.ok){hasOk=true;st=`<span style="color:var(--green);font-size:10px;font-weight:700">● ${h.latency_ms??'ok'}ms</span>`;}
      else{hasDead=true;st='<span style="color:var(--red);font-size:10px;font-weight:700">● خراب</span>';}
    }
    const isAct=activeAddr===ip;
    const style=isAct?'gap:6px;direction:ltr;border:1px solid var(--accent);background:rgba(59,130,246,0.12)':'gap:6px;direction:ltr';
    const star=isAct?'<span title="ورودی فعال" style="color:var(--accent)">★</span>':'';
    return `<span class="cfg-sub-tag" style="${style}">${star}<button type="button" onclick="applyCleanIp('${esc(ip)}','default')" title="تنظیم به‌عنوان ورودی اصلی" style="background:none;border:none;color:inherit;cursor:pointer;font-family:ui-monospace,monospace;padding:0">${esc(ip)}</button>${st}<button type="button" onclick="applyCleanIp('${esc(ip)}','remove')" title="حذف از استخر" style="background:none;border:none;color:var(--red);cursor:pointer;padding:0;font-weight:700">×</button></span>`;
  }).join('');
  if(fastBtn)fastBtn.style.display=hasOk?'inline-flex':'none';
  if(pruneBtn)pruneBtn.style.display=hasDead?'inline-flex':'none';
}
async function rescanPoolBrowser(){
  const ips=_poolCandidateList();
  if(!ips.length){toast('استخر و IP ورودی خالی است','err');return;}
  const btn=document.getElementById('sc-btn-pool-browser');
  const badge=document.getElementById('sc-summary-badge');
  btn.disabled=true;
  if(badge)badge.textContent=`در حال تست استخر (0/${ips.length})...`;
  try{
    let done=0,working=0;
    const results=[];
    for(let i=0;i<ips.length;i+=6){
      const batch=ips.slice(i,i+6);
      await Promise.all(batch.map(async ip=>{
        const res=await probeIpBrowser(ip,2500);
        window._poolHealth[ip]={ok:res.ok,verified_origin:false,latency_ms:res.latency_ms};
        results.push({ip,operator:'POOL',source:'pool',ok:res.ok,verified_origin:false,latency_ms:res.latency_ms});
        done++;if(res.ok)working++;
      }));
      if(badge)badge.textContent=`اسکن استخر: ${done}/${ips.length} (${working} سالم)`;
      results.sort((a,b)=>(a.ok===b.ok)?((a.latency_ms??99999)-(b.latency_ms??99999)):(a.ok?-1:1));
      window._scanResults=[...results];
      renderScanResults();
      renderScannerPool();
    }
    showVerifyDiagnosis('sc-pool-status',working>0,`اسکن مجدد استخر تمام شد: ${working} از ${ips.length} IP از اینترنت شما پاسخ‌گو است.`);
    toast(`اسکن استخر تمام شد: ${working}/${ips.length} سالم`,working?'ok':'err');
  }catch(e){toast('خطا در اسکن استخر','err');}
  finally{btn.disabled=false;}
}
async function rescanPoolServer(){
  const ips=_poolCandidateList();
  if(!ips.length){toast('استخر و IP ورودی خالی است','err');return;}
  const btn=document.getElementById('sc-btn-pool-server');
  const badge=document.getElementById('sc-summary-badge');
  btn.disabled=true;
  if(badge)badge.textContent='در حال تست استخر از سرور...';
  try{
    const r=await authF('/api/scanner/run',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({ips})});
    const d=await r.json();
    const list=(d.results||[]).map(x=>({...x,operator:'POOL',source:'pool'}));
    list.forEach(x=>{window._poolHealth[x.ip]={ok:x.ok,verified_origin:x.verified_origin,latency_ms:x.latency_ms};});
    window._scanResults=list;
    renderScanResults();
    renderScannerPool();
    showVerifyDiagnosis('sc-pool-status',d.working>0,`تست استخر از سرور: ${d.working}/${d.tested} پاسخ‌گو (${d.verified} تایید دامنه).`);
    if(badge)badge.textContent=`استخر از سرور: ${d.working}/${d.tested} سالم`;
    toast(`تست استخر تمام شد: ${d.working} سالم`,d.working?'ok':'err');
  }catch(e){toast('خطا در تست استخر از سرور','err');}
  finally{btn.disabled=false;}
}
async function applyFastestPoolIp(){
  const s=window._stealthState||{};
  const pool=(s.clean_ips||[]).slice();
  const healthy=pool.filter(ip=>window._poolHealth[ip]?.ok).sort((a,b)=>(window._poolHealth[a]?.latency_ms??99999)-(window._poolHealth[b]?.latency_ms??99999));
  if(!healthy.length){toast('ابتدا اسکن مجدد استخر را بزنید','err');return;}
  await applyCleanIp(healthy[0],'default');
}
async function pruneDeadPoolIps(){
  const s=window._stealthState||{};
  const pool=s.clean_ips||[];
  const alive=pool.filter(ip=>!(ip in window._poolHealth)||window._poolHealth[ip].ok);
  const removed=pool.length-alive.length;
  if(!removed){toast('IP خرابی در استخر علامت‌گذاری نشده است','ok');return;}
  const patch={clean_ips:alive};
  const cur=(s.default_address||'').trim();
  if(cur&&window._poolHealth[cur]&&!window._poolHealth[cur].ok&&alive.length){
    const fastest=alive.slice().sort((a,b)=>(window._poolHealth[a]?.latency_ms??99999)-(window._poolHealth[b]?.latency_ms??99999))[0];
    patch.default_address=fastest;
  }
  try{
    const r=await authF('/api/stealth',{method:'PATCH',headers:{'Content-Type':'application/json'},body:JSON.stringify(patch)});
    if(!r.ok)throw new Error();
    const updated=await r.json();
    window._stealthState=updated;
    document.getElementById('st-addr').value=updated.default_address||'';
    renderScannerPool();
    loadLinks();fetchDefaultUri();
    showVerifyDiagnosis('sc-pool-status',true,`${removed} IP خراب از استخر حذف شد. ${alive.length} IP در استخر باقی ماند.`);
    toast(`${removed} IP خراب حذف شد ✓`,'ok');
  }catch(e){toast('خطا در پاکسازی استخر','err');}
}
function renderScanResults(){
  const body=document.getElementById('sc-results-body');
  const fastBtn=document.getElementById('sc-btn-fastest');
  const list=window._scanResults||[];
  if(!list.length){
    body.innerHTML='<tr><td colspan="5" style="padding:18px;text-align:center;color:var(--t3)">موردی یافت نشد</td></tr>';
    if(fastBtn)fastBtn.style.display='none';
    return;
  }
  const hasOk=list.some(r=>r.ok);
  if(fastBtn)fastBtn.style.display=hasOk?'inline-flex':'none';
  body.innerHTML=list.map(r=>{
    const lat=r.latency_ms!=null?(r.latency_ms+' ms'):'—';
    const badge=r.verified_origin
      ?'<span class="badge bg-green">✓ تایید سرور</span>'
      :(r.ok?'<span class="badge bg-blue">✓ پاسخ‌گو</span>':'<span class="badge bg-red">✗ تایم‌اوت</span>');
    return `<tr style="border-bottom:1px solid var(--card-b)">
      <td style="padding:8px;font-family:ui-monospace,monospace;direction:ltr">${esc(r.ip)}</td>
      <td style="padding:8px">${esc(r.operator||'CF')} · <span style="color:var(--t3)">${esc(r.source||'')}</span></td>
      <td style="padding:8px;direction:ltr">${lat}</td>
      <td style="padding:8px">${badge}</td>
      <td style="padding:8px;display:flex;gap:6px;flex-wrap:wrap">
        <button class="btn btn-sm btn-p" onclick="applyCleanIp('${esc(r.ip)}','default')"><i class="ti ti-check"></i> تنظیم IP ورودی</button>
        <button class="btn btn-sm btn-g" onclick="applyCleanIp('${esc(r.ip)}','pool')"><i class="ti ti-plus"></i> استخر</button>
      </td>
    </tr>`;
  }).join('');
}
async function _singleBrowserProbe(ip,timeoutMs){
  const ctrl=new AbortController();
  const timer=setTimeout(()=>ctrl.abort(),timeoutMs);
  const t0=performance.now();
  try{
    await fetch('https://'+ip+'/cdn-cgi/trace',{mode:'no-cors',cache:'no-store',signal:ctrl.signal});
    clearTimeout(timer);
    return {ok:true,latency_ms:Math.max(1,Math.round(performance.now()-t0))};
  }catch(e){
    clearTimeout(timer);
    const dt=Math.round(performance.now()-t0);
    if(e&&e.name!=='AbortError'&&dt>=15&&dt<timeoutMs-150){
      return {ok:true,latency_ms:dt};
    }
    return {ok:false,latency_ms:null};
  }
}
async function probeIpBrowser(ip,timeoutMs=2500){
  const r1=await _singleBrowserProbe(ip,timeoutMs);
  if(!r1.ok)return r1;
  const r2=await _singleBrowserProbe(ip,timeoutMs);
  if(!r2.ok)return r1;
  return {ok:true,latency_ms:Math.max(1,Math.round((r1.latency_ms+r2.latency_ms)/2))};
}
async function runBrowserScan(){
  const btn=document.getElementById('sc-btn-browser');
  const badge=document.getElementById('sc-summary-badge');
  const src=document.getElementById('sc-source').value;
  const op=document.getElementById('sc-op').value;
  const count=Number(document.getElementById('sc-count').value)||30;
  btn.disabled=true;badge.textContent='در حال دریافت لیست...';
  try{
    let candidates=[];
    if(src==='custom'){
      const lines=document.getElementById('sc-custom-text').value.split(/\r?\n/).map(x=>x.trim()).filter(Boolean);
      if(lines.some(x=>x.includes('/'))){
        const r=await authF('/api/scanner/run',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({source:'custom',custom_text:document.getElementById('sc-custom-text').value,count})});
        const d=await r.json();
        candidates=(d.results||[]).map(x=>({ip:x.ip,operator:x.operator,source:x.source}));
      }else{
        candidates=lines.slice(0,count).map(l=>({ip:l.split(/[\s,:]+/)[0],operator:'CUSTOM',source:'custom'}));
      }
    }else{
      const r=await authF('/api/scanner/candidates?source='+encodeURIComponent(src)+'&operator='+encodeURIComponent(op)+'&count='+count);
      const d=await r.json();
      candidates=d.candidates||[];
    }
    if(!candidates.length){toast('کاندیدی برای تست پیدا نشد','err');return;}
    window._scanResults=candidates.map(c=>({ip:c.ip,operator:c.operator,source:c.source,ok:false,verified_origin:false,latency_ms:null}));
    let done=0,working=0;
    for(let i=0;i<candidates.length;i+=6){
      const batch=candidates.slice(i,i+6);
      await Promise.all(batch.map(async (c,idx)=>{
        const res=await probeIpBrowser(c.ip,2500);
        window._scanResults[i+idx]={...c,ok:res.ok,verified_origin:false,latency_ms:res.latency_ms};
        done++;if(res.ok)working++;
      }));
      badge.textContent=`تست از ایران: ${done}/${candidates.length} (${working} سالم)`;
      window._scanResults.sort((a,b)=>(a.ok===b.ok)?((a.latency_ms??99999)-(b.latency_ms??99999)):(a.ok?-1:1));
      renderScanResults();
    }
    toast(`اسکن از اینترنت شما تمام شد: ${working} IP سالم`,working?'ok':'err');
  }catch(e){toast('خطا در اسکن مرورگر','err');}
  finally{btn.disabled=false;}
}
async function runServerScan(){
  const btn=document.getElementById('sc-btn-server');
  const badge=document.getElementById('sc-summary-badge');
  const src=document.getElementById('sc-source').value;
  const op=document.getElementById('sc-op').value;
  const count=Number(document.getElementById('sc-count').value)||30;
  const custom_text=document.getElementById('sc-custom-text').value;
  btn.disabled=true;badge.textContent='در حال تست از سرور...';
  try{
    const r=await authF('/api/scanner/run',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({source:src,operator:op,count,custom_text})});
    const d=await r.json();
    window._scanResults=d.results||[];
    renderScanResults();
    badge.textContent=`تست سرور: ${d.working}/${d.tested} سالم (${d.verified} تایید دامنه)`;
    toast(`تست سرور تمام شد: ${d.working} سالم`,d.working?'ok':'err');
  }catch(e){toast('خطا در تست سرور','err');badge.textContent='خطا';}
  finally{btn.disabled=false;}
}
function showVerifyDiagnosis(boxId,ok,msg,forceIp='',forceMode=''){
  const box=document.getElementById(boxId);
  if(!box)return;
  box.style.display='block';
  const cls=ok?'cl':'cl amber';
  const forceBtn=(!ok&&forceIp)?` <button type="button" class="btn btn-sm btn-o" style="margin-right:auto" onclick="applyCleanIp('${esc(forceIp)}','${esc(forceMode)}',true)">اعمال اجباری</button>`:'';
  box.innerHTML=`<div class="${cls}" style="margin:0;align-items:center"><i class="ti ${ok?'ti-circle-check':'ti-alert-triangle'}"></i><span style="flex:1">${esc(msg)}</span>${forceBtn}</div>`;
}
async function verifyCurrentRoute(){
  const btn=document.getElementById('sc-btn-verify');
  btn.disabled=true;
  try{
    const r=await authF('/api/scanner/verify-route',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({
      address:document.getElementById('st-addr').value.trim(),
      host:document.getElementById('st-host').value.trim(),
      sni:document.getElementById('st-sni').value.trim(),
    })});
    const d=await r.json();
    showVerifyDiagnosis('sc-verify-box',!!d.verified_origin,d.diagnosis||'نتیجه نامشخص');
    toast(d.verified_origin?'مسیر تایید شد ✓':'مسیر خطا دارد',d.verified_origin?'ok':'err');
  }catch(e){toast('خطا در تست مسیر','err');}
  finally{btn.disabled=false;}
}
async function verifySettingsRoute(){
  try{
    const r=await authF('/api/scanner/verify-route',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({
      address:document.getElementById('st-addr').value.trim(),
      host:document.getElementById('st-host').value.trim(),
      sni:document.getElementById('st-sni').value.trim(),
    })});
    const d=await r.json();
    showVerifyDiagnosis('st-verify-msg',!!d.verified_origin,d.diagnosis||'نتیجه نامشخص');
  }catch(e){toast('خطا در تست','err');}
}
function applyPaasPreset(){
  document.getElementById('st-global-mbps').value='25';
  document.getElementById('st-max-conns').value='48';
  document.getElementById('st-ed').value='2048';
  document.getElementById('st-pad').value='100-1000';
  document.getElementById('st-xmux').checked=false;
  document.getElementById('st-probe').checked=true;
  document.getElementById('st-hide-status').checked=true;
  document.getElementById('st-paas').checked=true;
  document.getElementById('st-shaping').checked=true;
  document.getElementById('st-block-abuse').checked=true;
  document.getElementById('st-doh').checked=true;
  toast('پریست ضد بن اعمال شد — دکمه ذخیره را بزنید','ok');
}
function renderCfWorkerCode(){
  const el=document.getElementById('cf-worker-code');
  if(!el)return;
  const host=location.host;
  el.textContent=`export default {\n  async fetch(request) {\n    const url = new URL(request.url);\n    url.hostname = "${host}";\n    const req = new Request(url.toString(), {\n      method: request.method,\n      headers: request.headers,\n      body: request.body,\n      redirect: "manual"\n    });\n    return fetch(req);\n  }\n};`;
}
function copyCfWorker(){
  const el=document.getElementById('cf-worker-code');
  if(!el)return;
  navigator.clipboard.writeText(el.textContent).then(()=>toast('کد Cloudflare Worker کپی شد ✓','ok'));
}
async function applyCleanIp(ip,mode,force=false){
  try{
    const r=await authF('/api/scanner/apply',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({
      ip,mode,force,
      host:document.getElementById('st-host').value.trim(),
      sni:document.getElementById('st-sni').value.trim(),
    })});
    if(r.status===422){
      const err=await r.json().catch(()=>({}));
      showVerifyDiagnosis('sc-verify-box',false,err.diagnosis||'مسیر تایید نشد',ip,mode);
      toast('این IP با Host/SNI فعلی تایید نشد','err');
      return;
    }
    if(!r.ok)throw new Error();
    const s=await r.json();
    window._stealthState=s;
    document.getElementById('st-addr').value=s.default_address||'';
    const box=document.getElementById('sc-verify-box');
    if(box&&mode!=='remove')showVerifyDiagnosis('sc-verify-box',true,`IP ${ip} با موفقیت اعمال شد و مسیر تایید شده است.`);
    renderScannerPool();
    loadLinks();fetchDefaultUri();
    toast(mode==='remove'?`IP ${ip} حذف شد`:`IP ${ip} روی سایت اعمال شد ✓`,'ok');
  }catch(e){toast('خطا در اعمال IP','err');}
}
async function toggleMultiIpSub(checked){
  try{
    const r=await authF('/api/scanner/apply',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({multi_ip_sub:!!checked})});
    if(!r.ok)throw new Error();
    window._stealthState=await r.json();
    renderScannerPool();
    toast(checked?'لینک چندگانه سابسکریپشن فعال شد ✓':'حالت تک‌IP فعال شد','ok');
  }catch(e){toast('خطا در تغییر حالت استخر','err');}
}
async function applyFastestIp(){
  const best=(window._scanResults||[]).find(r=>r.verified_origin)||(window._scanResults||[]).find(r=>r.ok);
  if(!best){toast('IP سالمی یافت نشد','err');return;}
  await applyCleanIp(best.ip,'both');
}
async function testOutboundProxy(inputId,msgId){
  const el=document.getElementById(inputId),box=document.getElementById(msgId);
  if(!box)return;
  box.style.display='flex';
  box.className='cl';
  box.style.background='var(--accent-d)';
  box.style.borderColor='rgba(59,130,246,.3)';
  box.innerHTML='<i class="ti ti-loader-2" style="animation:spin 1s linear infinite"></i><span>در حال بررسی IP و کشور خروجی...</span>';
  try{
    const r=await authF('/api/scanner/test-proxy',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({proxy_url:el?el.value.trim():''})});
    const d=await r.json();
    if(d.ok){
      const kind=d.mode==='proxy'?'از طریق پروکسی':'خروجی مستقیم سرور';
      showVerifyDiagnosis(msgId,true,`${kind}: ${d.ip} · کشور: ${d.country} (${d.country_code})${d.city?' · '+d.city:''}${d.isp?' · '+d.isp:''} · تاخیر: ${d.latency_ms} ms`);
    }else{
      showVerifyDiagnosis(msgId,false,d.error||'بررسی خروجی ناموفق بود');
    }
  }catch(e){showVerifyDiagnosis(msgId,false,'خطا در ارتباط با سرور');}
}
async function loadStealth(){
  try{
    const r=await authF('/api/stealth');
    const s=await r.json();
    window._stealthState=s;
    window._wsPrefix=s.ws_prefix||'/api/v1/sync';
    document.getElementById('st-addr').value=s.default_address||'';
    document.getElementById('st-sni').value=s.default_sni||'';
    document.getElementById('st-host').value=s.default_host||'';
    document.getElementById('st-decoy').value=s.decoy_url||'';
    document.getElementById('st-panel').value=s.panel_path||'/console';
    document.getElementById('st-ws-prefix').value=s.ws_prefix||'/api/v1/sync';
    document.getElementById('st-xhttp-prefix').value=s.xhttp_prefix||'/api/v2/stream';
    document.getElementById('st-ed').value=s.ws_early_data??2048;
    document.getElementById('st-pad').value=s.xhttp_padding||'100-1000';
    document.getElementById('st-global-mbps').value=s.global_rate_limit_mbps??25;
    document.getElementById('st-max-conns').value=s.max_egress_conns??64;
    document.getElementById('st-outbound-proxy').value=s.default_outbound_proxy||'';
    document.getElementById('st-xmux').checked=!!s.xhttp_xmux;
    document.getElementById('st-probe').checked=!!s.strict_probe_defense;
    document.getElementById('st-hide-status').checked=!!s.hide_public_status;
    document.getElementById('st-legacy').checked=!!s.allow_legacy_paths;
    document.getElementById('st-paas').checked=s.paas_safe_mode!==false;
    document.getElementById('st-shaping').checked=s.traffic_shaping!==false;
    document.getElementById('st-block-abuse').checked=s.block_abuse_egress!==false;
    document.getElementById('st-doh').checked=s.doh_enabled!==false;
    renderScannerPool();
  }catch(e){}
}
async function saveStealth(){
  const body={
    default_address:document.getElementById('st-addr').value.trim(),
    default_sni:document.getElementById('st-sni').value.trim(),
    default_host:document.getElementById('st-host').value.trim(),
    decoy_url:document.getElementById('st-decoy').value.trim(),
    panel_path:document.getElementById('st-panel').value.trim()||'/console',
    ws_prefix:document.getElementById('st-ws-prefix').value.trim()||'/api/v1/sync',
    xhttp_prefix:document.getElementById('st-xhttp-prefix').value.trim()||'/api/v2/stream',
    ws_early_data:Number(document.getElementById('st-ed').value)||0,
    xhttp_padding:document.getElementById('st-pad').value.trim()||'100-1000',
    global_rate_limit_mbps:Number(document.getElementById('st-global-mbps').value)||0,
    max_egress_conns:Number(document.getElementById('st-max-conns').value)||64,
    default_outbound_proxy:document.getElementById('st-outbound-proxy').value.trim(),
    xhttp_xmux:document.getElementById('st-xmux').checked,
    strict_probe_defense:document.getElementById('st-probe').checked,
    hide_public_status:document.getElementById('st-hide-status').checked,
    allow_legacy_paths:document.getElementById('st-legacy').checked,
    paas_safe_mode:document.getElementById('st-paas').checked,
    traffic_shaping:document.getElementById('st-shaping').checked,
    block_abuse_egress:document.getElementById('st-block-abuse').checked,
    doh_enabled:document.getElementById('st-doh').checked,
  };
  try{
    const r=await authF('/api/stealth',{method:'PATCH',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
    if(!r.ok)throw new Error();
    const updated=await r.json();
    window._stealthState=updated;
    window._wsPrefix=updated.ws_prefix||'/api/v1/sync';
    document.getElementById('st-addr').value=updated.default_address||'';
    document.getElementById('st-sni').value=updated.default_sni||'';
    document.getElementById('st-host').value=updated.default_host||'';
    document.getElementById('st-outbound-proxy').value=updated.default_outbound_proxy||'';
    renderScannerPool();
    toast('تنظیمات ضد فیلتر ذخیره شد ✓','ok');
    loadLinks();fetchDefaultUri();
    if(updated.panel_path&&updated.panel_path!==location.pathname){
      location.href=updated.panel_path;
    }
  }catch(e){toast('خطا در ذخیره تنظیمات','err')}
}
function wsLog(c,m){const l=document.getElementById('ws-log'),p=document.createElement('p');const colors={ok:'#34D399',err:'#F87171',info:'#7BAED4',sent:'#FCD34D'};p.style.color=colors[c]||'#fff';p.textContent='['+new Date().toLocaleTimeString('fa-IR')+'] '+m;l.appendChild(p);l.scrollTop=l.scrollHeight}
function wsConn(){const u=document.getElementById('ws-uuid').value.trim();if(!u){toast('UUID را وارد کنید','err');return}const url=(location.protocol==='https:'?'wss':'ws')+'://'+location.host+window._wsPrefix+'/'+u;wsLog('info','اتصال: '+url);ws=new WebSocket(url);ws.onopen=()=>wsLog('ok','✓ متصل - UUID معتبر');ws.onerror=()=>wsLog('err','✗ خطا - UUID نامعتبر یا غیرفعال');ws.onmessage=m=>wsLog('info','دریافت '+(m.data.size||m.data.length)+' byte');ws.onclose=e=>wsLog('err','قطع ('+e.code+')'+(e.code===1008?' - دسترسی رد شد':''))}
function wsSend(){const m=document.getElementById('ws-msg').value;if(!m||!ws||ws.readyState!==1)return;ws.send(m);wsLog('sent','ارسال: '+m);document.getElementById('ws-msg').value=''}
function wsDisc(){if(ws)ws.close()}
document.addEventListener('DOMContentLoaded',async()=>{
  await checkAuth();
  initCharts();
  renderCfWorkerCode();
  document.getElementById('set-host').textContent=location.host;
  document.getElementById('sub-all-url')&&(document.getElementById('sub-all-url').textContent=location.protocol+'//'+location.host+'/api/export/all');
  fetchStats();fetchDefaultUri();loadLinks();loadSubs();loadStealth();
  setInterval(fetchStats,4000);
  setInterval(()=>{
    if(document.getElementById('pg-links').classList.contains('on'))loadLinks();
    if(document.getElementById('pg-subgroups').classList.contains('on'))loadSubs();
    if(document.getElementById('pg-subscriptions').classList.contains('on'))loadSubsPage();
    if(document.getElementById('pg-connections').classList.contains('on'))loadConns();
    if(document.getElementById('pg-logs').classList.contains('on'))loadActivity();
  },5000);
});
</script>
</body></html>"""


# جایگزینی نهایی لوگو در صفحات استاتیک (LOGIN_HTML / DASHBOARD_HTML)
LOGIN_HTML = LOGIN_HTML.replace("__LOGO_B64__", LOGO_B64)
DASHBOARD_HTML = DASHBOARD_HTML.replace("__LOGO_B64__", LOGO_B64)


def login_page_html(panel_path: str = "/console") -> str:
    return LOGIN_HTML.replace("__PANEL_PATH__", panel_path)


def dashboard_page_html(panel_path: str = "/console") -> str:
    return DASHBOARD_HTML.replace("__PANEL_PATH__", panel_path)

def group_page_html(handle: str) -> str:
    """صفحه پابلیک باندل v3 — طراحی حرفه‌ای‌تر: لینک کانال پنهان با دکمه نمایش، صفحه‌ی رمز با طراحی ویژه"""
    return f"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0">
<link rel="icon" type="image/png" href="data:image/png;base64,{LOGO_B64}">
<title>Access Group</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@tabler/icons-webfont@3.19.0/dist/tabler-icons.min.css">
<style>
*{{margin:0;padding:0;box-sizing:border-box;-webkit-tap-highlight-color:transparent}}
:root{{
  --bg:#060a14;--bg2:#0a1020;--bg3:#0d1428;
  --card:#0c1326;--card-b:rgba(96,148,246,0.12);--card-bh:rgba(96,148,246,0.28);
  --accent:#3B7CF6;--accent2:#6EA3FF;--accent-d:rgba(59,124,246,0.1);
  --green:#1FB87E;--green-bg:rgba(31,184,126,0.1);--green-t:#3FD79C;
  --red:#EF4444;--red-bg:rgba(239,68,68,0.1);--red-t:#FB8585;
  --amber:#F2A33D;--amber-bg:rgba(242,163,61,0.1);--amber-t:#F9C988;
  --purple:#9D7BF0;--purple-bg:rgba(157,123,240,0.1);--purple-t:#BCA4F7;
  --t1:#EFF4FF;--t2:#8AA0C4;--t3:#48577A;
  --radius:18px;--shadow:0 12px 40px rgba(0,0,0,0.45);
  --serif:'Vazirmatn',sans-serif;
}}
[data-theme="light"]{{
  --bg:#F0F3FA;--bg2:#E5ECF8;--bg3:#D9E3F4;
  --card:#FFFFFF;--card-b:rgba(59,124,246,0.14);--card-bh:rgba(59,124,246,0.32);
  --accent:#2E63D6;--accent2:#1E4CB8;--accent-d:rgba(46,99,214,0.08);
  --green:#0E9A6A;--green-bg:rgba(14,154,106,0.08);--green-t:#0A7553;
  --red:#DC2626;--red-bg:rgba(220,38,38,0.08);--red-t:#A51E1E;
  --amber:#C97A12;--amber-bg:rgba(201,122,18,0.08);--amber-t:#8F5A0C;
  --purple:#7350D6;--purple-bg:rgba(115,80,214,0.08);--purple-t:#5A3CAD;
  --t1:#101A30;--t2:#48577A;--t3:#8694B0;
  --shadow:0 12px 36px rgba(20,40,90,0.12);
}}
html,body{{min-height:100%;background:var(--bg);font-family:var(--serif);color:var(--t1);font-size:14px;transition:background .35s,color .35s}}
.bg-fx{{position:fixed;inset:0;background:radial-gradient(ellipse 70% 45% at 50% -8%,rgba(59,124,246,0.13),transparent 62%),var(--bg);z-index:0;pointer-events:none;transition:background .35s}}
.grid-fx{{position:fixed;inset:0;background-image:linear-gradient(rgba(96,148,246,0.025) 1px,transparent 1px),linear-gradient(90deg,rgba(96,148,246,0.025) 1px,transparent 1px);background-size:46px 46px;z-index:0;pointer-events:none}}
.wrap{{position:relative;z-index:10;max-width:800px;margin:0 auto;padding:24px 16px 64px}}
.top{{display:flex;align-items:center;justify-content:space-between;margin-bottom:26px;gap:10px}}
.brand{{display:flex;align-items:center;gap:11px;min-width:0}}
.brand-img{{width:40px;height:40px;border-radius:50%;overflow:hidden;border:1px solid var(--card-b);box-shadow:0 0 14px rgba(139,92,246,.3),0 0 8px rgba(59,130,246,.25);flex-shrink:0}}
.brand-img img{{width:100%;height:100%;object-fit:cover}}
.brand-name{{font-size:14.5px;font-weight:800;color:var(--t1);letter-spacing:-.01em}}
.brand-sub{{font-size:9.5px;color:var(--t3);font-weight:500}}
.top-actions{{display:flex;align-items:center;gap:6px;flex-shrink:0}}
.icon-btn{{width:36px;height:36px;border-radius:11px;background:var(--card);border:1px solid var(--card-b);color:var(--t2);display:flex;align-items:center;justify-content:center;font-size:16px;cursor:pointer;transition:.18s}}
.icon-btn:hover{{background:var(--accent-d);color:var(--accent2);border-color:var(--card-bh)}}

.sub-info{{background:var(--card);border:1px solid var(--card-b);border-radius:22px;padding:24px 24px 22px;margin-bottom:16px;box-shadow:var(--shadow);position:relative;overflow:hidden}}
.sub-info::before{{content:'';position:absolute;top:0;right:0;width:160px;height:160px;background:radial-gradient(circle at top right,rgba(59,124,246,.1),transparent 70%);pointer-events:none}}
.sub-eyebrow{{font-size:10px;font-weight:700;color:var(--accent2);text-transform:uppercase;letter-spacing:.12em;margin-bottom:8px;display:flex;align-items:center;gap:6px}}
.sub-eyebrow i{{font-size:13px}}
.sub-name{{font-size:23px;font-weight:800;color:var(--t1);margin-bottom:6px;letter-spacing:-.02em}}
.sub-desc{{font-size:12.5px;color:var(--t2);line-height:1.8;margin-bottom:14px}}
.sub-meta-row{{font-size:10.5px;color:var(--t3);margin-bottom:14px;display:flex;align-items:center;gap:6px}}
.sub-sub-box{{background:var(--accent-d);border:1px solid var(--card-b);border-radius:13px;padding:12px 14px;display:flex;align-items:center;gap:9px;flex-wrap:wrap}}
.sub-sub-url{{font-family:ui-monospace,monospace;font-size:10px;color:var(--accent2);word-break:break-all;flex:1;min-width:140px}}

.stats-bar{{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-bottom:18px}}
.stat-card{{background:var(--card);border:1px solid var(--card-b);border-radius:16px;padding:16px 17px;transition:.2s}}
.stat-card:hover{{border-color:var(--card-bh);transform:translateY(-1px)}}
.stat-label{{font-size:9px;color:var(--t3);font-weight:700;text-transform:uppercase;letter-spacing:.07em;margin-bottom:7px}}
.stat-val{{font-size:22px;font-weight:800;color:var(--t1);line-height:1;letter-spacing:-.01em}}
.stat-sub{{font-size:9.5px;color:var(--t3);margin-top:6px}}

.copy-all-bar{{display:flex;align-items:center;gap:12px;background:linear-gradient(120deg,var(--accent) 0%,#2952C8 100%);border-radius:18px;padding:16px 19px;margin-bottom:18px;box-shadow:0 10px 30px rgba(59,124,246,.28);flex-wrap:wrap}}
.copy-all-text{{flex:1;min-width:160px}}
.copy-all-title{{font-size:13.5px;font-weight:800;color:#fff;display:flex;align-items:center;gap:6px}}
.copy-all-sub{{font-size:10px;color:rgba(255,255,255,.78);margin-top:3px}}
.copy-all-btn{{background:#fff;color:#1D4ED8;border:none;border-radius:12px;padding:10px 19px;font-family:inherit;font-size:12.5px;font-weight:800;cursor:pointer;display:flex;align-items:center;gap:6px;transition:.18s;white-space:nowrap}}
.copy-all-btn:hover{{transform:translateY(-1px);box-shadow:0 6px 16px rgba(0,0,0,.22)}}
.copy-all-btn:active{{transform:translateY(0) scale(.98)}}

.cfg-title{{font-size:12px;font-weight:800;color:var(--t2);margin-bottom:13px;display:flex;align-items:center;gap:6px;text-transform:uppercase;letter-spacing:.07em}}
.cfg-title i{{color:var(--accent);font-size:15px}}
.cfg-grid{{display:grid;gap:13px}}

/* ── کارت کانال به‌شکل بلیط دسترسی (signature element) ── */
.cfg-card{{background:var(--card);border:1px solid var(--card-b);border-radius:18px;transition:all .2s;position:relative;overflow:hidden}}
.cfg-card:hover{{border-color:var(--card-bh);box-shadow:var(--shadow)}}
.cfg-top{{padding:17px 19px 15px;position:relative}}
.cfg-top::after{{content:'';position:absolute;top:0;right:0;width:3px;height:100%;background:var(--green)}}
.cfg-card.inactive .cfg-top::after{{background:var(--red)}}
.cfg-head{{display:flex;align-items:flex-start;justify-content:space-between;gap:8px;margin-bottom:12px;flex-wrap:wrap}}
.cfg-label{{font-size:14.5px;font-weight:700;color:var(--t1)}}
.cfg-badges{{display:flex;gap:5px;flex-wrap:wrap;margin-top:6px}}
.proto-chip{{font-size:9px;padding:3px 8px;border-radius:7px;font-weight:800;letter-spacing:.02em}}
.pc-ws{{background:var(--accent-d);color:var(--accent2)}}
.pc-duplex{{background:var(--purple-bg);color:var(--purple-t)}}
.pc-ultra{{background:var(--green-bg);color:var(--green-t)}}
.cfg-status{{display:flex;align-items:center;gap:5px;font-size:10px;font-weight:700;padding:4px 10px;border-radius:20px;white-space:nowrap}}
.cfg-status.ok{{background:var(--green-bg);color:var(--green-t)}}
.cfg-status.no{{background:var(--red-bg);color:var(--red-t)}}
.cfg-usage{{margin-bottom:4px}}
.ubar{{height:6px;border-radius:4px;background:rgba(96,148,246,0.1);overflow:hidden;margin-bottom:5px}}
.ubar-f{{height:100%;border-radius:4px;transition:width .5s ease}}
.utxt{{font-size:10px;color:var(--t3);display:flex;justify-content:space-between}}

/* خط جداکننده‌ی بلیطی با دندانه‌های گرد، شبیه پاره‌خط بُرد بلیط */
.cfg-tear{{position:relative;height:0;border-top:1.5px dashed var(--card-b);margin:0 19px}}
.cfg-tear::before,.cfg-tear::after{{content:'';position:absolute;top:50%;width:18px;height:18px;border-radius:50%;background:var(--bg);transform:translateY(-50%);border:1px solid var(--card-b)}}
.cfg-tear::before{{right:-28px}}
.cfg-tear::after{{left:-28px}}

.cfg-bottom{{padding:15px 19px 18px}}
.cfg-link-toggle{{width:100%;display:flex;align-items:center;justify-content:space-between;gap:10px;background:transparent;border:1px dashed var(--card-b);border-radius:11px;padding:10px 13px;cursor:pointer;font-family:inherit;color:var(--t2);font-size:11.5px;font-weight:600;transition:.15s}}
.cfg-link-toggle:hover{{background:var(--accent-d);border-color:var(--card-bh);color:var(--accent2)}}
.cfg-link-toggle .ltl{{display:flex;align-items:center;gap:7px}}
.cfg-link-toggle i.ti-chevron-down{{transition:transform .2s}}
.cfg-link-toggle.open i.ti-chevron-down{{transform:rotate(180deg)}}
.cfg-edge-wrap{{display:grid;grid-template-rows:0fr;transition:grid-template-rows .25s ease}}
.cfg-edge-wrap.open{{grid-template-rows:1fr}}
.cfg-edge-inner{{overflow:hidden}}
.cfg-edge{{background:rgba(0,0,0,.22);border:1px solid var(--card-b);border-radius:10px;padding:11px 13px;font-size:9.8px;font-family:ui-monospace,monospace;color:var(--accent2);word-break:break-all;line-height:1.7;margin-top:9px;max-height:90px;overflow-y:auto}}
[data-theme="light"] .cfg-edge{{background:rgba(46,99,214,.05)}}
.cfg-actions{{display:flex;gap:7px;flex-wrap:wrap;margin-top:11px}}
.btn{{font-family:inherit;font-size:11.5px;font-weight:700;border-radius:10px;padding:8px 15px;cursor:pointer;display:inline-flex;align-items:center;gap:5px;border:none;transition:all .15s;white-space:nowrap}}
.btn i{{font-size:13px}}
.btn-p{{background:linear-gradient(135deg,#2F8FFF,#8B5CF6);color:#fff;box-shadow:0 3px 14px rgba(139,92,246,.35)}}
.btn-p:hover{{background:var(--accent2)}}
.btn-g{{background:var(--accent-d);color:var(--accent2);border:1px solid rgba(96,148,246,.16)}}
.btn-g:hover{{background:rgba(96,148,246,.2)}}
.btn-pur{{background:var(--purple-bg);color:var(--purple-t);border:1px solid rgba(157,123,240,.2)}}
.btn-pur:hover{{background:rgba(157,123,240,.22)}}
.conn-chip{{display:inline-flex;align-items:center;gap:4px;font-size:9.5px;padding:3px 8px;border-radius:20px;background:var(--green-bg);color:var(--green-t);font-weight:700}}
.dot{{width:5px;height:5px;border-radius:50%;background:var(--green);display:inline-block;animation:pulse 2s infinite}}
@keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.25}}}}

/* ── صفحه‌ی قفل / رمز ── */
.lock-stage{{display:flex;align-items:center;justify-content:center;min-height:78vh;padding:20px 0}}
.lock-card{{background:var(--card);border:1px solid var(--card-b);border-radius:26px;padding:0;text-align:center;max-width:380px;width:100%;box-shadow:var(--shadow);overflow:hidden;position:relative}}
.lock-banner{{background:linear-gradient(150deg,rgba(59,124,246,.16),rgba(59,124,246,.02) 70%);padding:38px 30px 26px;position:relative}}
.lock-shield{{width:64px;height:64px;border-radius:18px;background:var(--accent-d);border:1px solid var(--card-bh);display:flex;align-items:center;justify-content:center;margin:0 auto 18px;position:relative}}
.lock-shield::after{{content:'';position:absolute;inset:-7px;border-radius:22px;border:1px solid var(--card-b);animation:breathe 2.6s ease-in-out infinite}}
@keyframes breathe{{0%,100%{{transform:scale(1);opacity:.5}}50%{{transform:scale(1.08);opacity:0}}}}
.lock-shield i{{font-size:28px;color:var(--accent2)}}
.lock-title{{font-size:18px;font-weight:800;margin-bottom:6px;color:var(--t1);letter-spacing:-.01em}}
.lock-sub{{font-size:12px;color:var(--t3);line-height:1.7}}
.lock-form{{padding:24px 30px 30px}}
.lock-field{{position:relative;margin-bottom:13px}}
.lock-inp{{width:100%;padding:13px 44px 13px 44px;border-radius:13px;border:1px solid var(--card-b);background:rgba(0,0,0,.2);color:var(--t1);font-family:inherit;font-size:14px;outline:none;text-align:center;letter-spacing:.14em;transition:.18s}}
[data-theme="light"] .lock-inp{{background:rgba(46,99,214,.04)}}
.lock-inp:focus{{border-color:var(--accent);box-shadow:0 0 0 3px var(--accent-d)}}
.lock-eye{{position:absolute;left:13px;top:50%;transform:translateY(-50%);background:none;border:none;color:var(--t3);cursor:pointer;font-size:16px;padding:4px;display:flex}}
.lock-eye:hover{{color:var(--accent2)}}
.lock-lockicon{{position:absolute;right:14px;top:50%;transform:translateY(-50%);color:var(--t3);font-size:15px;pointer-events:none}}
.lock-err{{color:var(--red-t);font-size:11.5px;margin-bottom:10px;min-height:16px;display:flex;align-items:center;justify-content:center;gap:5px}}
.lock-btn{{width:100%;justify-content:center;padding:13px;font-size:13px;border-radius:13px}}
.lock-footer{{padding:14px 30px;border-top:1px solid var(--card-b);font-size:10px;color:var(--t3);display:flex;align-items:center;justify-content:center;gap:6px}}

.empty-state{{text-align:center;padding:80px 20px;color:var(--t3)}}
.empty-state i{{font-size:38px;display:block;margin-bottom:14px}}

.toast{{position:fixed;bottom:22px;left:50%;transform:translateX(-50%) translateY(40px);background:var(--card);border:1px solid var(--card-b);color:var(--t1);border-radius:12px;padding:10px 20px;font-size:12.5px;font-weight:600;opacity:0;transition:all .25s;z-index:999;pointer-events:none;display:flex;align-items:center;gap:7px;box-shadow:var(--shadow);white-space:nowrap}}
.toast.show{{opacity:1;transform:translateX(-50%) translateY(0)}}
.toast.ok{{border-color:rgba(31,184,126,.35);background:var(--green-bg);color:var(--green-t)}}

.qr-modal{{display:none;position:fixed;inset:0;background:rgba(0,0,0,.72);z-index:600;align-items:center;justify-content:center;backdrop-filter:blur(6px);padding:20px}}
.qr-modal.open{{display:flex}}
.qr-box{{background:var(--card);border:1px solid var(--card-b);border-radius:22px;padding:26px;text-align:center;max-width:340px;width:100%;box-shadow:var(--shadow)}}
.qr-title{{font-size:13.5px;font-weight:800;margin-bottom:16px;color:var(--t1)}}
.qr-img{{border-radius:14px;overflow:hidden;margin-bottom:15px}}
.qr-img img{{width:100%;display:block;background:#fff;padding:10px;border-radius:14px}}

.footer{{text-align:center;padding-top:28px;font-size:10.5px;color:var(--t3)}}
.footer a{{color:var(--accent2);font-weight:700}}

@media(max-width:520px){{
  .stats-bar{{grid-template-columns:1fr 1fr}}
  .stats-bar .stat-card:nth-child(3){{grid-column:1/-1}}
  .sub-name{{font-size:19px}}
  .copy-all-bar{{flex-direction:column;align-items:stretch}}
  .copy-all-btn{{justify-content:center}}
  .wrap{{padding:16px 12px 50px}}
  .lock-banner{{padding:32px 22px 22px}}
  .lock-form{{padding:20px 22px 26px}}
}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
</style>
</head>
<body>
<div class="bg-fx"></div><div class="grid-fx"></div>
<div class="toast" id="toast"></div>
<div class="qr-modal" id="qr-modal" onclick="this.classList.remove('open')">
  <div class="qr-box" onclick="event.stopPropagation()">
    <div class="qr-title" id="qr-label">QR Code</div>
    <div class="qr-img"><img id="qr-img" src="" alt="QR"></div>
    <button class="btn btn-g" style="width:100%;justify-content:center" onclick="document.getElementById('qr-modal').classList.remove('open')"><i class="ti ti-x"></i> بستن</button>
  </div>
</div>
<div class="wrap">
  <div class="top">
    <div class="brand">
      <div class="brand-img"><img src="data:image/png;base64,{LOGO_B64}" alt="Edge"></div>
      <div><div class="brand-name">Edge Group</div><div class="brand-sub">v11</div></div>
    </div>
    <div class="top-actions">
      <button class="icon-btn" id="theme-toggle" onclick="toggleTheme()" title="تغییر تم"><i class="ti ti-sun" id="theme-icon"></i></button>
      
    </div>
  </div>
  <div id="root">
    <div class="empty-state"><i class="ti ti-loader-2" style="animation:spin 1s linear infinite"></i>در حال بارگذاری...</div>
  </div>
  <div class="footer">Edge Panel v11</div>
</div>
<script>
const UUID_KEY='{handle}';
let savedPw='';

let isDark=localStorage.getItem('edge-pub-theme')!=='light';
function applyTheme(dark){{
  document.documentElement.setAttribute('data-theme',dark?'dark':'light');
  document.getElementById('theme-icon').className='ti '+(dark?'ti-sun':'ti-moon');
}}
function toggleTheme(){{isDark=!isDark;localStorage.setItem('edge-pub-theme',isDark?'dark':'light');applyTheme(isDark)}}
applyTheme(isDark);

function toast(msg,type=''){{
  const t=document.getElementById('toast');
  t.textContent=msg;t.className='toast show'+(type?' '+type:'');
  setTimeout(()=>t.classList.remove('show'),2400);
}}
function esc(s){{return String(s||'').replace(/[&<>"']/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c]))}}
function fmtB(b){{if(!b||b===0)return '0 B';if(b<1024)return b+' B';if(b<1024**2)return (b/1024).toFixed(1)+' KB';if(b<1024**3)return (b/1024**2).toFixed(2)+' MB';return (b/1024**3).toFixed(2)+' GB'}}
function toFa(n){{return String(n).replace(/\\d/g,d=>'۰۱۲۳۴۵۶۷۸۹'[d])}}
function protoChip(p){{
  if(p==='duplex-auto')return '<span class="proto-chip pc-ultra"><i class="ti ti-shield-bolt"></i> DUPLEX · AUTO</span>';
  if(p==='duplex-stream')return '<span class="proto-chip pc-ultra"><i class="ti ti-bolt"></i> DUPLEX ULTRA</span>';
  if(p&&p.startsWith('duplex'))return '<span class="proto-chip pc-duplex">'+esc(p)+'</span>';
  return '<span class="proto-chip pc-ws">EDGE · WS</span>';
}}

function showQR(label,link){{
  document.getElementById('qr-label').textContent=label;
  document.getElementById('qr-img').src='https://api.qrserver.com/v1/create-qr-code/?size=260x260&data='+encodeURIComponent(link);
  document.getElementById('qr-modal').classList.add('open');
}}

function toggleLink(i){{
  const wrap=document.getElementById('vw-'+i);
  const btn=document.getElementById('vt-'+i);
  const open=wrap.classList.toggle('open');
  btn.classList.toggle('open',open);
  btn.querySelector('.ltl span').textContent = open ? 'پنهان کردن لینک' : 'نمایش لینک کانال';
}}

async function loadData(pw=''){{
  const url='/api/public/group/'+UUID_KEY+(pw?'?pw='+encodeURIComponent(pw):'');
  const r=await fetch(url);
  return r.json();
}}

function renderLock(name,errMsg=''){{
  document.getElementById('root').innerHTML=`
    <div class="lock-stage">
      <div class="lock-card">
        <div class="lock-banner">
          <div class="lock-shield"><i class="ti ti-shield-lock"></i></div>
          <div class="lock-title">${{esc(name)}}</div>
          <div class="lock-sub">این گروه با رمز محافظت شده. برای دیدن کانال‌ها رمز رو وارد کنید.</div>
        </div>
        <div class="lock-form">
          <div class="lock-err" id="lock-err">${{errMsg ? '<i class="ti ti-alert-circle"></i> '+esc(errMsg) : ''}}</div>
          <div class="lock-field">
            <i class="ti ti-lock lock-lockicon"></i>
            <input class="lock-inp" type="password" id="lock-pw" placeholder="••••••••" autofocus>
            <button class="lock-eye" type="button" onclick="togglePwVis()"><i class="ti ti-eye" id="lock-eye-icon"></i></button>
          </div>
          <button class="btn btn-p lock-btn" onclick="submitLock()"><i class="ti ti-lock-open"></i> ورود به گروه</button>
        </div>
        <div class="lock-footer"><i class="ti ti-shield-check"></i> اتصال شما رمزنگاری‌شده است</div>
      </div>
    </div>
  `;
  const inp=document.getElementById('lock-pw');
  inp.addEventListener('keydown',e=>{{if(e.key==='Enter')submitLock()}});
}}

function togglePwVis(){{
  const inp=document.getElementById('lock-pw');
  const icon=document.getElementById('lock-eye-icon');
  const toText = inp.type==='password';
  inp.type = toText ? 'text' : 'password';
  icon.className = 'ti '+(toText ? 'ti-eye-off' : 'ti-eye');
}}

async function submitLock(){{
  const pw=document.getElementById('lock-pw').value;
  const data=await loadData(pw);
  if(data.locked){{renderLock(data.name,'رمز اشتباه است');return}}
  savedPw=pw;
  renderContent(data);
}}

function renderContent(d){{
  const activeCount=d.links.filter(l=>l.active).length;
  const baseSubUrl = d.feed_url || (window.location.protocol + '//' + window.location.host + '/g/' + UUID_KEY);
  const subUrl = baseSubUrl + (savedPw ? '?pw=' + encodeURIComponent(savedPw) : '');

  window._subUrl  = subUrl;
  window._subName = d.name;
  window._links   = d.links.map(l => ({{
    edge : l.share_uri,
    sub   : l.feed_url + (savedPw ? '?pw=' + encodeURIComponent(savedPw) : ''),
    label : l.label,
  }}));

  document.getElementById('root').innerHTML=`
    <div class="sub-info">
      <div class="sub-eyebrow"><i class="ti ti-folders"></i> گروه دسترسی</div>
      <div class="sub-name">${{esc(d.name)}}</div>
      ${{d.desc ? `<div class="sub-desc">${{esc(d.desc)}}</div>` : ''}}
      <div class="sub-meta-row"><i class="ti ti-clock"></i> آخرین بروزرسانی: ${{new Date().toLocaleTimeString('fa-IR')}}</div>
      <div class="sub-sub-box">
        <span class="sub-sub-url">${{esc(subUrl)}}</span>
        <button class="btn btn-pur" style="padding:7px 12px;font-size:10.5px"
          onclick="navigator.clipboard.writeText(window._subUrl).then(()=>toast('لینک باندل کپی شد ✓','ok'))">
          <i class="ti ti-copy"></i> کپی لینک باندل
        </button>
        <button class="btn btn-g" style="padding:7px 12px;font-size:10.5px"
          onclick="showQR(window._subName + ' — کل گروه', window._subUrl)">
          <i class="ti ti-qrcode"></i> QR کل
        </button>
      </div>
    </div>

    <div class="copy-all-bar">
      <div class="copy-all-text">
        <div class="copy-all-title"><i class="ti ti-copy"></i> کپی همه‌ی کانال‌ها</div>
        <div class="copy-all-sub">تمام لینک‌های فعال این گروه را یک‌جا کپی کن</div>
      </div>
      <button class="copy-all-btn" onclick="copyAllConfigs()"><i class="ti ti-clipboard-copy"></i> کپی همه (${{toFa(activeCount)}})</button>
    </div>

    <div class="stats-bar">
      <div class="stat-card">
        <div class="stat-label">کانال‌های فعال</div>
        <div class="stat-val">${{toFa(activeCount)}}</div>
        <div class="stat-sub">از ${{toFa(d.links.length)}} کانال</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">اتصالات زنده</div>
        <div class="stat-val">${{toFa(d.active_connections)}}</div>
        <div class="stat-sub" style="color:var(--green-t);display:flex;align-items:center;gap:4px"><span class="dot"></span> آنلاین</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">کل مصرف</div>
        <div class="stat-val" style="font-size:17px;margin-top:3px">${{esc(d.total_used_fmt)}}</div>
        <div class="stat-sub">همه کانال‌ها</div>
      </div>
    </div>

    <div class="cfg-title"><i class="ti ti-link"></i> کانال‌ها (${{toFa(d.links.length)}} عدد)</div>
    <div class="cfg-grid">
      ${{d.links.map((l, i) => {{
        const pct = l.limit_bytes === 0 ? 0 : Math.min(100, l.used_bytes / l.limit_bytes * 100);
        const bc  = pct > 90 ? 'var(--red)' : pct > 70 ? 'var(--amber)' : 'var(--green)';
        const lim = l.limit_bytes === 0 ? '∞' : fmtB(l.limit_bytes);
        return `
          <div class="cfg-card${{l.active ? '' : ' inactive'}}">
            <div class="cfg-top">
              <div class="cfg-head">
                <div>
                  <div class="cfg-label">${{esc(l.label)}}</div>
                  <div class="cfg-badges">
                    ${{protoChip(l.transport)}}
                    ${{l.connections > 0 ? `<span class="conn-chip"><span class="dot"></span> ${{toFa(l.connections)}} اتصال</span>` : ''}}
                  </div>
                </div>
                <span class="cfg-status ${{l.active ? 'ok' : 'no'}}">${{l.active ? '<i class="ti ti-circle-check"></i> فعال' : '<i class="ti ti-circle-x"></i> غیرفعال'}}</span>
              </div>
              <div class="cfg-usage">
                <div class="ubar"><div class="ubar-f" style="width:${{pct}}%;background:${{bc}}"></div></div>
                <div class="utxt"><span>${{esc(l.used_fmt)}} مصرف شده</span><span>سهمیه: ${{lim}}</span></div>
              </div>
            </div>
            <div class="cfg-tear"></div>
            <div class="cfg-bottom">
              <button class="cfg-link-toggle" id="vt-${{i}}" onclick="toggleLink(${{i}})">
                <span class="ltl"><i class="ti ti-eye"></i> <span>نمایش لینک کانال</span></span>
                <i class="ti ti-chevron-down"></i>
              </button>
              <div class="cfg-edge-wrap" id="vw-${{i}}">
                <div class="cfg-edge-inner">
                  <div class="cfg-edge">${{esc(l.share_uri)}}</div>
                </div>
              </div>
              <div class="cfg-actions">
                <button class="btn btn-p"
                  onclick="navigator.clipboard.writeText(window._links[${{i}}].edge).then(()=>toast('لینک کپی شد ✓','ok'))">
                  <i class="ti ti-copy"></i> کپی لینک
                </button>
                <button class="btn btn-g"
                  onclick="showQR(window._links[${{i}}].label, window._links[${{i}}].edge)">
                  <i class="ti ti-qrcode"></i> QR
                </button>
              </div>
            </div>
          </div>
        `;
      }}).join('')}}
    </div>
  `;
  setTimeout(() => autoRefresh(), 30000);
}}

function copyAllConfigs(){{
  const links=window._links||[];
  if(!links.length){{toast('کانالی برای کپی نیست','');return}}
  const text=links.map(l=>l.edge).join('\\n');
  navigator.clipboard.writeText(text).then(()=>toast('همه‌ی '+toFa(links.length)+' کانال کپی شد ✓','ok'));
}}

async function autoRefresh(){{
  try{{
    const data = await loadData(savedPw);
    if (!data.locked) renderContent(data);
  }} catch(e) {{}}
}}

async function init(){{
  try{{
    const data = await loadData();
    if (data.locked) {{ renderLock(data.name); return; }}
    renderContent(data);
  }} catch(e) {{
    document.getElementById('root').innerHTML =
      '<div class="empty-state" style="color:var(--red-t)"><i class="ti ti-alert-circle"></i>خطا در بارگذاری</div>';
  }}
}}

init();
</script>
</body></html>"""


# ══════════════════════════════════════════════════════════════════════════════
# Landing page — what a visitor (or a reviewer) sees at the root.
# ══════════════════════════════════════════════════════════════════════════════
LANDING_HTML = r"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Edge Notes — سرویس پیام‌رسانی سبک</title>
<meta name="description" content="یک لایه‌ی سبک برای انتقال لحظه‌ای داده بین اپلیکیشن‌ها: کانال مشترک، دسترسی گروهی و کنترل مصرف، بدون نیاز به زیرساخت پیچیده.">
<meta property="og:title" content="Edge Notes">
<meta property="og:description" content="کانال‌های لحظه‌ای برای اپ‌های کوچک.">
<meta property="og:type" content="website">
<style>
  :root{
    --bg:#080d15; --bg2:#0d1420; --card:#101a28; --line:#1b2739;
    --ink:#e8f1fb; --ink2:#93a9c2; --ink3:#5f7893;
    --accent:#4f8cff; --accent2:#8b6cf5; --green:#33d6a6;
    color-scheme: dark;
  }
  @media (prefers-color-scheme: light){
    :root{
      --bg:#f6f8fc; --bg2:#ffffff; --card:#ffffff; --line:#e2e8f2;
      --ink:#0d1a2b; --ink2:#43566d; --ink3:#7b8ea6;
      color-scheme: light;
    }
  }
  *{box-sizing:border-box}
  body{
    margin:0; background:var(--bg); color:var(--ink);
    font-family:"Vazirmatn","Segoe UI",system-ui,-apple-system,sans-serif;
    -webkit-font-smoothing:antialiased; line-height:1.75;
  }
  a{color:inherit;text-decoration:none}
  .wrap{max-width:1040px;margin:0 auto;padding:0 24px}
  header{
    position:sticky;top:0;z-index:9;backdrop-filter:blur(14px);
    background:color-mix(in srgb,var(--bg) 78%,transparent);
    border-bottom:1px solid var(--line);
  }
  .bar{display:flex;align-items:center;justify-content:space-between;height:66px}
  .brand{display:flex;align-items:center;gap:10px;font-weight:800;font-size:19px;letter-spacing:.4px}
  .mark{
    width:30px;height:30px;border-radius:9px;display:grid;place-items:center;
    background:linear-gradient(135deg,var(--accent),var(--accent2));color:#fff;
    font-size:15px;font-weight:900;box-shadow:0 6px 18px -6px var(--accent);
  }
  nav{display:flex;align-items:center;gap:22px;font-size:13.5px;color:var(--ink2)}
  nav a:hover{color:var(--ink)}
  .btn{
    display:inline-flex;align-items:center;gap:7px;border-radius:10px;
    padding:9px 16px;font-size:13px;font-weight:600;border:1px solid var(--line);
    background:var(--card);color:var(--ink);transition:.15s;
  }
  .btn:hover{border-color:var(--accent);color:var(--accent)}
  .btn-primary{
    background:linear-gradient(135deg,var(--accent),var(--accent2));
    border:none;color:#fff;box-shadow:0 10px 26px -12px var(--accent);
  }
  .btn-primary:hover{filter:brightness(1.08);color:#fff}
  .hero{padding:88px 0 64px;text-align:center}
  .pill{
    display:inline-flex;align-items:center;gap:8px;font-size:12px;color:var(--ink2);
    border:1px solid var(--line);border-radius:999px;padding:5px 14px;background:var(--card);
  }
  .dot{width:7px;height:7px;border-radius:50%;background:var(--green);box-shadow:0 0 0 3px color-mix(in srgb,var(--green) 18%,transparent)}
  h1{font-size:clamp(30px,5vw,50px);line-height:1.28;margin:22px 0 16px;font-weight:800;letter-spacing:-.5px}
  h1 span{background:linear-gradient(120deg,var(--accent),var(--accent2));-webkit-background-clip:text;background-clip:text;color:transparent}
  .lede{font-size:16px;color:var(--ink2);max-width:620px;margin:0 auto 30px}
  .cta{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
  section{padding:18px 0 26px}
  .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(268px,1fr));gap:16px;margin-top:26px}
  .card{
    background:var(--card);border:1px solid var(--line);border-radius:16px;padding:22px;
    transition:.18s;
  }
  .card:hover{transform:translateY(-3px);border-color:color-mix(in srgb,var(--accent) 45%,var(--line))}
  .card h3{margin:0 0 8px;font-size:15px;font-weight:700}
  .card p{margin:0;font-size:13.5px;color:var(--ink2);line-height:1.8}
  .ico{
    width:38px;height:38px;border-radius:11px;display:grid;place-items:center;margin-bottom:14px;
    background:color-mix(in srgb,var(--accent) 14%,transparent);color:var(--accent);
  }
  .steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px;margin-top:22px}
  .step{display:flex;gap:12px;align-items:flex-start;font-size:13.5px;color:var(--ink2)}
  .num{
    flex:0 0 auto;width:26px;height:26px;border-radius:8px;display:grid;place-items:center;
    background:color-mix(in srgb,var(--accent2) 15%,transparent);color:var(--accent2);
    font-weight:700;font-size:12px;
  }
  .statusbar{
    display:flex;flex-wrap:wrap;gap:10px 26px;align-items:center;
    border:1px solid var(--line);border-radius:14px;background:var(--card);
    padding:16px 22px;font-size:13px;color:var(--ink2);margin-top:26px;
  }
  .statusbar b{color:var(--ink);font-weight:600}
  h2.section-title{font-size:13px;font-weight:700;color:var(--ink3);letter-spacing:1.5px;margin:44px 0 0;text-transform:uppercase}
  footer{border-top:1px solid var(--line);margin-top:52px;padding:26px 0 38px;font-size:12.5px;color:var(--ink3)}
  footer .wrap{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;align-items:center}
  footer a:hover{color:var(--ink2)}
  @media (max-width:620px){ nav{gap:14px} nav a.hide-sm{display:none} .hero{padding:56px 0 34px} }
</style>
</head>
<body>
<header>
  <div class="wrap bar">
    <div class="brand"><div class="mark">E</div> Edge</div>
    <nav>
      <a href="#features">امکانات</a>
      <a href="#how" class="hide-sm">نحوه‌ی کار</a>
      <a href="#status" class="hide-sm">وضعیت</a>
      <a class="btn btn-primary" href="/console">ورود به کنسول</a>
    </nav>
  </div>
</header>

<main class="wrap">
  <div class="hero">
    <span class="pill"><span class="dot"></span> سرویس در حال اجراست</span>
    <h1>کانال‌های لحظه‌ای،<br><span>بدون پیچیدگی.</span></h1>
    <p class="lede">
      یک لایه‌ی سبک برای انتقال داده بین اپلیکیشن‌هاست: یک کانال باز کن،
      دسترسی را با یک گروه به اشتراک بگذار، و مصرف هر کانال را دقیق زیر نظر داشته باش.
    </p>
    <div class="cta">
      <a class="btn btn-primary" href="/console">شروع کنید</a>
      <a class="btn" href="#features">بیشتر بدانید</a>
    </div>
  </div>

  <h2 class="section-title" id="features">امکانات</h2>
  <div class="grid">
    <div class="card">
      <div class="ico">◈</div>
      <h3>کانال لحظه‌ای</h3>
      <p>هر کانال یک مسیر مستقیم و کم‌تأخیر است؛ بدون صف‌های اضافه و بدون بازنویسی داده.</p>
    </div>
    <div class="card">
      <div class="ico">◍</div>
      <h3>گروه‌های دسترسی</h3>
      <p>چند کانال را در یک گروه بگذارید و با یک نشانی مشترک، همه را یک‌جا تحویل بدهید.</p>
    </div>
    <div class="card">
      <div class="ico">◔</div>
      <h3>سهمیه و پهنای باند</h3>
      <p>برای هر کانال سقف حجم، سقف سرعت و تعداد دستگاه هم‌زمان تعیین کنید.</p>
    </div>
    <div class="card">
      <div class="ico">◇</div>
      <h3>پایش زنده</h3>
      <p>ترافیک ساعتی، اتصال‌های فعال و گزارش رخدادها، همه در یک صفحه.</p>
    </div>
    <div class="card">
      <div class="ico">◈</div>
      <h3>کنترل از چت</h3>
      <p>اگر ترجیح می‌دهید پنل را باز نکنید، همان کارها از یک ربات خصوصی هم انجام می‌شود.</p>
    </div>
    <div class="card">
      <div class="ico">◍</div>
      <h3>ماندگاری وضعیت</h3>
      <p>کانال‌ها و سهمیه‌ها روی دیسک ذخیره می‌شوند و با راه‌اندازی مجدد از بین نمی‌روند.</p>
    </div>
  </div>

  <h2 class="section-title" id="how">نحوه‌ی کار</h2>
  <div class="steps">
    <div class="step"><div class="num">۱</div><div>یک کانال بسازید؛ شناسه‌ی یکتا و تنظیماتش خودکار تولید می‌شود.</div></div>
    <div class="step"><div class="num">۲</div><div>سهمیه را مشخص کنید یا نامحدود بگذارید.</div></div>
    <div class="step"><div class="num">۳</div><div>نشانی کانال را در اپ خود وارد کنید.</div></div>
    <div class="step"><div class="num">۴</div><div>مصرف و اتصال‌ها را از کنسول دنبال کنید.</div></div>
  </div>

  <h2 class="section-title" id="status">وضعیت سرویس</h2>
  <div class="statusbar">
    <span><span class="dot"></span> <b>عملیاتی</b></span>
    <span>نقطه‌ی تحویل: <b>لبه‌ی اروپا</b></span>
    <span>پروتکل انتقال: <b>امن، روی HTTPS</b></span>
    <span>پشتیبان‌گیری وضعیت: <b>فعال</b></span>
  </div>
</main>

<footer>
  <div class="wrap">
    <span>© Edge — ساخته‌شده برای اپ‌های کوچک.</span>
    <span><a href="/console">کنسول</a> · <a href="/api/status">وضعیت</a></span>
  </div>
</footer>
</body>
</html>"""


# ══════════════════════════════════════════════════════════════════════════════
# Not-found page — shown to browsers that ask for something we do not serve.
# ══════════════════════════════════════════════════════════════════════════════
NOT_FOUND_HTML = r"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>پیدا نشد · Edge</title>
<style>
  :root{--bg:#080d15;--card:#101a28;--line:#1b2739;--ink:#e8f1fb;--ink2:#93a9c2;--accent:#4f8cff;color-scheme:dark}
  @media (prefers-color-scheme:light){:root{--bg:#f6f8fc;--card:#fff;--line:#e2e8f2;--ink:#0d1a2b;--ink2:#43566d;color-scheme:light}}
  *{box-sizing:border-box}
  body{
    margin:0;min-height:100vh;display:grid;place-items:center;background:var(--bg);color:var(--ink);
    font-family:"Vazirmatn","Segoe UI",system-ui,sans-serif;padding:24px;
  }
  .box{text-align:center;max-width:420px}
  .code{font-size:64px;font-weight:800;letter-spacing:-2px;color:var(--accent);line-height:1}
  h1{font-size:19px;margin:14px 0 8px;font-weight:700}
  p{color:var(--ink2);font-size:13.5px;margin:0 0 22px;line-height:1.8}
  a{
    display:inline-block;padding:9px 18px;border-radius:10px;font-size:13px;font-weight:600;
    background:var(--card);border:1px solid var(--line);color:var(--ink);text-decoration:none;
  }
  a:hover{border-color:var(--accent);color:var(--accent)}
</style>
</head>
<body>
  <div class="box">
    <div class="code">۴۰۴</div>
    <h1>این نشانی وجود ندارد</h1>
    <p>ممکن است نشانی اشتباه باشد یا این منبع حذف شده باشد.</p>
    <a href="/">بازگشت به صفحه‌ی اصلی</a>
  </div>
</body>
</html>"""


def not_found_page() -> str:
    return NOT_FOUND_HTML

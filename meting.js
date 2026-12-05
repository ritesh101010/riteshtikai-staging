/* riteshtikai.com: anonieme bezoekersteller. Geen cookies, geen opslag in de browser, geen IP of persoonsgegevens.
   Telt alleen: welke pagina, via welke site iemand binnenkwam, telefoon of computer, en kliks op een paar knoppen. */
(function () {
  try {
    var host = location.hostname;
    if (host !== "riteshtikai.com" && host !== "www.riteshtikai.com") return;
    var ua = navigator.userAgent || "";
    if (navigator.webdriver || /bot|crawl|spider|preview|lighthouse|headless/i.test(ua)) return;
    if (navigator.doNotTrack === "1" || navigator.globalPrivacyControl) return;
    try { if (localStorage.getItem("tikai_geen_meting")) return; } catch (e) {}

    var URL_ = "https://aaatnragxoksbvbogmqx.supabase.co/rest/v1/site_meting";
    var KEY = "sb_publishable_4kqZJ1US0NbBvYx_ZHkvDQ_zHuZRWi6";
    function stuur(o) {
      try {
        fetch(URL_, { method: "POST", keepalive: true, headers: { apikey: KEY, Authorization: "Bearer " + KEY, "Content-Type": "application/json", Prefer: "return=minimal" }, body: JSON.stringify(o) }).catch(function () {});
      } catch (e) {}
    }
    function schoon(s, max) { return String(s || "").toLowerCase().replace(/[^a-z0-9\/_.-]/g, "").slice(0, max); }

    var ref = "";
    try { ref = document.referrer ? new URL(document.referrer).hostname.toLowerCase().replace(/^www\./, "") : ""; } catch (e) {}
    var eigen = ref === "riteshtikai.com";
    var utm = "";
    try { utm = schoon(new URLSearchParams(location.search).get("utm_source"), 40).replace(/[\/_]/g, ""); } catch (e) {}
    var bron = utm || (eigen ? "" : ref) || "direct";
    if (/linkedin|lnkd\.in/.test(bron)) bron = "linkedin";
    else if (/tiktok/.test(bron)) bron = "tiktok";
    else if (/instagram/.test(bron)) bron = "instagram";
    else if (/facebook|fb\./.test(bron)) bron = "facebook";
    else if (/google\./.test(bron) || bron === "google") bron = "google";
    else if (/bing\./.test(bron)) bron = "bing";
    else if (/^(t\.co|x\.com|twitter\.com)$/.test(bron)) bron = "x";
    bron = schoon(bron, 40).replace(/[\/_]/g, "") || "direct";

    var pad = schoon(location.pathname.replace(/index\.html$/, ""), 60) || "/";
    var telefoon = /Mobi|Android|iPhone|iPod/i.test(ua) || (window.matchMedia && matchMedia("(max-width: 700px)").matches);
    var binnen = !eigen || !!utm;
    stuur({ soort: "pagina", naam: pad, herkomst: binnen ? bron : null, apparaat: telefoon ? "telefoon" : "computer", binnenkomst: binnen });

    document.addEventListener("click", function (e) {
      var a = e.target && e.target.closest ? e.target.closest("a[href]") : null;
      if (!a) return;
      var h = a.getAttribute("href") || "", n = null;
      if (a.closest("#vrienden") && /^https?:/.test(h)) n = "vrienden";
      else if (/^\/academy\//.test(h) && pad.indexOf("/academy") !== 0) n = "academy";
      else if (/^\/(en\/)?ai-audit\//.test(h) && pad.indexOf("ai-audit") < 0) n = "ai-audit";
      else if (/^\/(en\/)?ai-nieuws\//.test(h) && pad.indexOf("ai-nieuws") < 0) n = "ai-nieuws";
      else if (/tiktok\.com/.test(h)) n = "tiktok";
      else if (/instagram\.com/.test(h)) n = "instagram";
      else if (/linkedin\.com/.test(h)) n = "linkedin";
      if (n) stuur({ soort: "klik", naam: n });
    }, true);
  } catch (e) {}
})();

/* Tik-AI Academy: gedeelde code (Supabase, helpers) */
(function () {
  const cfg = window.ACADEMY_SUPABASE;
  const sb = window.supabase.createClient(cfg.url, cfg.key, {
    auth: { flowType: "pkce", detectSessionInUrl: true, persistSession: true }
  });

  const A = {
    sb,
    NAAM: "Tik-AI Academy",
    UITGEVER: "Ritesh Tikai",
    SITE: "https://riteshtikai.com",
    async gebruiker() {
      const { data } = await sb.auth.getSession();
      return data.session ? data.session.user : null;
    },
    esc(t) {
      return String(t).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
    },
    datumNL(d) {
      return new Date(d).toLocaleDateString("nl-NL", { day: "numeric", month: "long", year: "numeric" });
    },
    certLink(id) {
      return A.SITE + "/academy/c/?id=" + encodeURIComponent(id);
    },
    linkedinLink(id, datum, titel) {
      const d = new Date(datum);
      const p = new URLSearchParams({
        startTask: "CERTIFICATION_NAME",
        name: titel ? A.NAAM + ": " + titel : A.NAAM,
        organizationId: "147078116",
        issueYear: String(d.getFullYear()),
        issueMonth: String(d.getMonth() + 1),
        certUrl: A.certLink(id),
        certId: id
      });
      return "https://www.linkedin.com/profile/add?" + p.toString();
    },
    async tel(soort, cursus, anders) {
      try {
        const u = await A.gebruiker();
        const rij = { soort, user_id: u ? u.id : null, cursus: cursus || "ai-slim-gebruiken" };
        const { error } = await sb.from("kliks").insert(rij);
        /* soort nog niet toegestaan in de database: tel hem onder de oude naam */
        if (error && anders) await sb.from("kliks").insert({ ...rij, soort: anders });
      } catch (e) { /* tellen mag nooit iets breken */ }
    },
    certHTML(c, titel) {
      return `<div class="cert" role="img" aria-label="Certificaat ${A.esc(A.NAAM)} voor ${A.esc(c.naam)}, ${A.datumNL(c.uitgegeven)}, ID ${A.esc(c.id)}">
        <div><p class="kick">Certificaat van voltooiing</p><div class="lijn2"></div></div>
        <div><p class="muted">${A.esc(A.NAAM)}</p><p class="naam gold">${A.esc(c.naam)}</p><p class="muted">${titel ? "heeft de cursus " + A.esc(titel) + " afgerond." : "heeft de cursus afgerond."}</p></div>
        <div class="cvoet"><span><b>${A.datumNL(c.uitgegeven)}</b>Datum</span><svg aria-hidden="true"><use href="#logo"/></svg><span style="text-align:right"><b>${A.esc(c.id)}</b>Certificaatnummer</span></div>
      </div>`;
    }
  };

  /* Certificaat als vast liggend A4 tekenen, zodat de PDF op elk apparaat gelijk is (ook op een telefoon). */
  A.certCanvas = async function (c, titel, schaal) {
    const W = 2000, H = 1414, k = schaal || 1;
    try { await Promise.all([document.fonts.load('600 60px Cinzel'), document.fonts.load('400 30px Sora'), document.fonts.load('800 30px Sora')]); } catch (e) {}
    const cv = document.createElement("canvas"); cv.width = W * k; cv.height = H * k;
    const x = cv.getContext("2d"); x.scale(k, k);
    /* Huisstijl Hemels, voorstel A: ivoorwit papier, dubbele gouden rand, marineblauwe tekst */
    x.fillStyle = "#fffdf6"; x.fillRect(0, 0, W, H);
    x.save(); x.translate(W / 2, 0); x.scale(1, (H * 0.7) / W);
    const gl = x.createRadialGradient(0, 0, 0, 0, 0, W);
    gl.addColorStop(0, "rgba(233,180,76,.22)"); gl.addColorStop(0.6, "rgba(255,255,255,0)");
    x.fillStyle = gl; x.fillRect(-W / 2, 0, W, W); x.restore();
    const goud = (y0, y1) => { const g = x.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, "#c99a3e"); g.addColorStop(0.5, "#a8761c"); g.addColorStop(1, "#6e4c0e"); return g; };
    x.strokeStyle = goud(0, H); x.lineWidth = 6; x.strokeRect(40, 40, W - 80, H - 80);
    x.lineWidth = 2; x.strokeRect(62, 62, W - 124, H - 124);
    const P = 170, INK = "#16365e", MUTED = "#4f6b8c";
    const gespatieerd = (t, px, y, sp) => { let cx = px; for (const ch of t) { x.fillText(ch, cx, y); cx += x.measureText(ch).width + sp; } };
    x.textBaseline = "alphabetic";
    x.font = "600 30px Cinzel, serif"; x.fillStyle = "#9a6514"; gespatieerd("CERTIFICAAT VAN VOLTOOIING", P, 215, 7);
    const lijn = x.createLinearGradient(P, 0, W - P, 0); lijn.addColorStop(0, "rgba(168,118,28,.7)"); lijn.addColorStop(1, "rgba(255,255,255,0)");
    x.fillStyle = lijn; x.fillRect(P, 245, W - 2 * P, 3);
    x.font = "400 38px Sora, sans-serif"; x.fillStyle = MUTED; x.fillText(A.NAAM, P, 640);
    let fs = 128; const naam = String(c.naam || "").toUpperCase();
    do { x.font = "600 " + fs + "px Cinzel, serif"; fs -= 4; } while (x.measureText(naam).width > W - 2 * P && fs > 40);
    x.fillStyle = goud(680, 790); x.fillText(naam, P, 780);
    x.font = "400 38px Sora, sans-serif"; x.fillStyle = MUTED;
    x.fillText(titel ? "heeft de cursus " + titel + " afgerond." : "heeft de cursus afgerond.", P, 860);
    const vy = H - 190;
    x.font = "800 34px Sora, sans-serif"; x.fillStyle = INK; x.fillText(A.datumNL(c.uitgegeven), P, vy);
    x.font = "400 28px Sora, sans-serif"; x.fillStyle = MUTED; x.fillText("Datum", P, vy + 44);
    x.textAlign = "right";
    x.font = "800 34px Sora, sans-serif"; x.fillStyle = INK; x.fillText(c.id, W - P, vy);
    x.font = "400 28px Sora, sans-serif"; x.fillStyle = MUTED; x.fillText("Certificaatnummer", W - P, vy + 44);
    x.save(); x.translate(W / 2 - 75, vy - 65); x.scale(2.5, 2.5);
    x.strokeStyle = goud(0, 60); x.fillStyle = goud(0, 60); x.lineJoin = "round";
    x.lineWidth = 0.9; x.stroke(new Path2D("M30 2 L31.4 28.6 L58 30 L31.4 31.4 L30 58 L28.6 31.4 L2 30 L28.6 28.6 Z"));
    x.save(); x.translate(30, 30); x.rotate(Math.PI / 4); x.translate(-30, -30); x.lineWidth = 0.6;
    x.stroke(new Path2D("M30 18 L30.6 29.4 L42 30 L30.6 30.6 L30 42 L29.4 30.6 L18 30 L29.4 29.4 Z")); x.restore();
    x.textAlign = "center"; x.font = "600 17px Cinzel, serif"; x.fillText("R", 19, 36); x.fillText("T", 41, 36);
    x.restore();
    return cv;
  };

  A.certPDF = async function (c, titel, schaal) {
    const cv = await A.certCanvas(c, titel, schaal);
    const b64 = cv.toDataURL("image/jpeg", 0.92).split(",")[1], bin = atob(b64);
    const jpg = new Uint8Array(bin.length); for (let i = 0; i < bin.length; i++) jpg[i] = bin.charCodeAt(i);
    const enc = new TextEncoder(), delen = [], off = []; let pos = 0;
    const zet = d => { const u = typeof d === "string" ? enc.encode(d) : d; delen.push(u); pos += u.length; };
    const obj = (n, t) => { off[n] = pos; zet(n + " 0 obj\n" + t + "\nendobj\n"); };
    const inhoud = "q 841.89 0 0 595.28 0 0 cm /Im0 Do Q";
    zet("%PDF-1.4\n");
    obj(1, "<< /Type /Catalog /Pages 2 0 R >>");
    obj(2, "<< /Type /Pages /Kids [3 0 R] /Count 1 >>");
    obj(3, "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 841.89 595.28] /Resources << /XObject << /Im0 4 0 R >> >> /Contents 5 0 R >>");
    off[4] = pos; zet("4 0 obj\n<< /Type /XObject /Subtype /Image /Width " + cv.width + " /Height " + cv.height + " /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length " + jpg.length + " >>\nstream\n"); zet(jpg); zet("\nendstream\nendobj\n");
    obj(5, "<< /Length " + inhoud.length + " >>\nstream\n" + inhoud + "\nendstream");
    const xref = pos;
    zet("xref\n0 6\n0000000000 65535 f \n" + [1, 2, 3, 4, 5].map(n => String(off[n]).padStart(10, "0") + " 00000 n \n").join(""));
    zet("trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n" + xref + "\n%%EOF\n");
    return new Blob(delen, { type: "application/pdf" });
  };

  A.downloadCert = async function (c, titel) {
    const blob = await A.certPDF(c, titel), a = document.createElement("a");
    a.href = URL.createObjectURL(blob); a.download = "certificaat-" + c.id + ".pdf";
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 60000);
  };
  /* Certificaat als staand beeld (1080 x 1920) voor een Instagram-story. */
  A.storyCanvas = async function (c, titel) {
    const W = 1080, H = 1920, P = 96;
    const cert = await A.certCanvas(c, titel, 1);
    const cv = document.createElement("canvas"); cv.width = W; cv.height = H;
    const x = cv.getContext("2d");
    const bg = x.createLinearGradient(0, 0, 0, H); bg.addColorStop(0, "#f7fbff"); bg.addColorStop(1, "#e3f2ff");
    x.fillStyle = bg; x.fillRect(0, 0, W, H);
    x.save(); x.translate(W / 2, 0); x.scale(1, 0.9);
    const gl = x.createRadialGradient(0, 0, 0, 0, 0, W);
    gl.addColorStop(0, "rgba(124,200,255,.45)"); gl.addColorStop(0.75, "rgba(255,255,255,0)");
    x.fillStyle = gl; x.fillRect(-W / 2, 0, W, W); x.restore();
    [[130, 300, 3, "#a8761c", .7], [850, 170, 3, "#2f7fbf", .7], [670, 520, 4, "#a8761c", .8], [90, 900, 3, "#2f7fbf", .6], [980, 1010, 3, "#a8761c", .6], [270, 1700, 3, "#2f7fbf", .6], [930, 1560, 3, "#a8761c", .7], [440, 1790, 4, "#2f7fbf", .8], [760, 1840, 3, "#a8761c", .5]]
      .forEach(([sx, sy, r, kl, a]) => { x.globalAlpha = a; x.fillStyle = kl; x.beginPath(); x.arc(sx, sy, r, 0, 7); x.fill(); });
    x.globalAlpha = 1; x.textBaseline = "alphabetic";
    x.font = "600 36px Cinzel, serif"; x.fillStyle = "#9a6514";
    let cx = P; for (const ch of "✦ " + A.NAAM.toUpperCase()) { x.fillText(ch, cx, 430); cx += x.measureText(ch).width + 8; }
    x.font = "800 128px Sora, sans-serif"; x.fillStyle = "#16365e"; x.fillText("Ik heb mijn", P - 4, 580);
    const g = x.createLinearGradient(0, 610, 0, 730); g.addColorStop(0, "#c99a3e"); g.addColorStop(0.5, "#a8761c"); g.addColorStop(1, "#6e4c0e");
    x.fillStyle = g; x.fillText("AI-certificaat.", P - 4, 716);
    const kw = 880, kh = kw * 1414 / 2000;
    x.save(); x.translate(W / 2, 1130); x.rotate(-4 * Math.PI / 180);
    x.shadowColor = "rgba(22,54,94,.22)"; x.shadowBlur = 90; x.shadowOffsetY = 20;
    x.fillStyle = "#fff"; x.fillRect(-kw / 2, -kh / 2, kw, kh);
    x.shadowColor = "transparent"; x.drawImage(cert, -kw / 2, -kh / 2, kw, kh);
    x.strokeStyle = "rgba(168,118,28,.6)"; x.lineWidth = 2; x.strokeRect(-kw / 2, -kh / 2, kw, kh);
    x.restore();
    x.font = "400 36px Sora, sans-serif"; x.fillStyle = "#4f6b8c";
    x.fillText("Haal die van jou op " + A.SITE.replace("https://", "") + "/academy", P, 1600);
    return cv;
  };
  A.storyBestand = async function (c, titel) {
    const cv = await A.storyCanvas(c, titel);
    const blob = await new Promise(r => cv.toBlob(r, "image/png"));
    return new File([blob], "certificaat-story-" + c.id + ".png", { type: "image/png" });
  };
  // Telefoon: deelmenu (kies Instagram, dan Story). Anders: beeld downloaden. Geeft "gedeeld", "gestopt" of "gedownload".
  A.deelStory = async function (bestand) {
    const mobiel = window.matchMedia && matchMedia("(pointer:coarse)").matches;
    if (mobiel && navigator.canShare && navigator.canShare({ files: [bestand] })) {
      try { await navigator.share({ files: [bestand] }); return "gedeeld"; }
      catch (e) { if (e && e.name === "AbortError") return "gestopt"; }
    }
    const a = document.createElement("a");
    a.href = URL.createObjectURL(bestand); a.download = bestand.name;
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 60000);
    return "gedownload";
  };
  // Na het versturen van een code: knop even op slot, zodat dubbel klikken geen tweede mail geeft
  A.wacht = (knop, sec) => {
    const tekst = knop.textContent; knop.disabled = true;
    const tik = () => { if (sec <= 0) { knop.disabled = false; knop.textContent = tekst; return; } knop.textContent = "Opnieuw sturen over " + sec + " s"; sec--; setTimeout(tik, 1000); };
    tik();
  };
  window.Academy = A;
})();

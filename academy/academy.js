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
        organizationName: A.UITGEVER,
        issueYear: String(d.getFullYear()),
        issueMonth: String(d.getMonth() + 1),
        certUrl: A.certLink(id),
        certId: id
      });
      return "https://www.linkedin.com/profile/add?" + p.toString();
    },
    async tel(soort, cursus) {
      try {
        const u = await A.gebruiker();
        await sb.from("kliks").insert({ soort, user_id: u ? u.id : null, cursus: cursus || "ai-slim-gebruiken" });
      } catch (e) { /* tellen mag nooit iets breken */ }
    },
    certHTML(c, titel) {
      return `<div class="cert" role="img" aria-label="Certificaat ${A.esc(A.NAAM)} voor ${A.esc(c.naam)}, ${A.datumNL(c.uitgegeven)}, ID ${A.esc(c.id)}">
        <div><p class="kick">Certificaat van voltooiing</p><div class="lijn2"></div></div>
        <div><p class="muted">${A.esc(A.NAAM)}</p><p class="naam gold">${A.esc(c.naam)}</p><p class="muted">${titel ? "heeft de cursus " + A.esc(titel) + " afgerond." : "heeft de cursus afgerond."}</p></div>
        <div class="cvoet"><span><b>${A.datumNL(c.uitgegeven)}</b>ID ${A.esc(c.id)}</span><svg aria-hidden="true"><use href="#logo"/></svg><span style="text-align:right"><b>${A.esc(A.UITGEVER)}</b>riteshtikai.com</span></div>
      </div>`;
    }
  };
  window.Academy = A;
})();

// Agent Content — app (Stein Technology). Banco: Supabase, schema agent_content (RLS por cliente).
import { createClient } from "https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/+esm";

const SUPABASE_URL = "https://oczbekngpvutbjwdcwvf.supabase.co";
const SUPABASE_KEY = "sb_publishable_fnQwJTplkSd-m9xRDo0Q3Q_HGN7d94C"; // chave pública (o RLS protege os dados)
const TERMS_VERSION = "1.2";
const PILOT_LIMIT = 10;
const sb = createClient(SUPABASE_URL, SUPABASE_KEY, { db: { schema: "agent_content" } });

const STAGES = ["Novo", "Comentou", "Chamado no PV", "Respondeu", "Em conversa", "Demonstração", "Proposta", "Cliente", "Descartado"];
const POST_STATUS = ["ideia", "rascunho", "pronto", "publicado", "adiado", "cancelado"];
const STATUS_LABEL = { ideia: "Ideia", rascunho: "Rascunho", pronto: "Pronto", publicado: "Publicado", adiado: "Adiado", cancelado: "Cancelado" };
const CLIENT_STATUS = ["Em implantação", "Ativo", "Inativo", "Piloto"];
const NUDGE_DAYS = 3;

const state = { session: null, me: null, route: "home", menuOpen: false };
const root = document.getElementById("root");

// ---------- utilidades ----------
const esc = (v) => String(v ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const dash = (v) => (v === null || v === undefined || v === "" ? "—" : esc(v));
const $ = (sel, el = document) => el.querySelector(sel);
const $$ = (sel, el = document) => [...el.querySelectorAll(sel)];
function toast(msg) { const t = document.getElementById("toast"); t.textContent = msg; t.classList.add("show"); clearTimeout(toast._t); toast._t = setTimeout(() => t.classList.remove("show"), 2800); }
function fmtDate(d) { if (!d) return "—"; const [y, m, day] = String(d).slice(0, 10).split("-"); return `${day}/${m}/${y}`; }
function daysSince(ts) { return ts ? Math.floor((Date.now() - new Date(ts).getTime()) / 86400000) : 0; }
function weekRange() { const now = new Date(); const dow = (now.getDay() + 6) % 7; const mon = new Date(now); mon.setDate(now.getDate() - dow); const sun = new Date(mon); sun.setDate(mon.getDate() + 6); const iso = (d) => d.toISOString().slice(0, 10); return [iso(mon), iso(sun)]; }
function friendlyError(error) {
  if (!error) return "";
  const m = error.message || String(error);
  if (/schema must be one of|PGRST106|Invalid schema/i.test(m)) return "O banco do Agent Content ainda não está liberado na API. O Denis precisa expor o schema agent_content no Supabase (Settings → API).";
  if (/Invalid login credentials/i.test(m)) return "E-mail ou senha não conferem.";
  if (/Email not confirmed/i.test(m)) return "Confirma o teu e-mail pelo link que mandamos antes de entrar.";
  if (/User already registered/i.test(m)) return "Esse e-mail já tem conta. Usa “Entrar”.";
  if (/Password should be at least/i.test(m)) return "A senha precisa de pelo menos 6 caracteres.";
  if (/row-level security/i.test(m)) return "Sem permissão para essa ação.";
  return m; // mensagens das travas do banco já vêm em português
}
async function q(promise) { const { data, error } = await promise; if (error) throw error; return data; }

// ---------- sessão ----------
async function loadMe() {
  const user = state.session?.user;
  if (!user) { state.me = null; return; }
  const rows = await q(sb.from("users").select("*").eq("id", user.id));
  if (rows.length) { state.me = rows[0]; return; }
  // primeiro acesso: cria o perfil do Agent Content (papel cliente, plano aguardando)
  const name = user.user_metadata?.name || user.email.split("@")[0];
  await q(sb.from("users").insert({ id: user.id, name, email: user.email }));
  const accepted = user.user_metadata?.terms_accepted;
  if (accepted) {
    await q(sb.from("consent_records").insert({ user_id: user.id, name, terms_version: accepted.version || TERMS_VERSION, accepted: accepted }));
  }
  state.me = (await q(sb.from("users").select("*").eq("id", user.id)))[0];
}
const isOwner = () => state.me?.role === "dono";
const hasAccess = () => isOwner() || ["piloto", "pago"].includes(state.me?.plan);

// ---------- rotas ----------
const ROUTES = {
  home: { group: "Início", label: "Painel", render: renderHome },
  agenda: { group: "Planejar", label: "Agenda", render: renderAgenda },
  leads: { group: "Vender", label: "Leads", render: renderLeads },
  clientes: { group: "Vender", label: "Clientes", render: renderClientes },
  produtos: { group: "Vender", label: "Produtos e Serviços", render: renderProdutos },
  relatorios: { group: "Medir", label: "Relatórios", render: renderRelatorios },
  usuarios: { group: "Ajustes", label: "Usuários", render: renderUsuarios, owner: true },
  config: { group: "Ajustes", label: "Configurações", render: renderConfig },
};
const MENU = [
  ["Início", ["home"]],
  ["Planejar", ["agenda"], ["Calendário", "Ideias", "Sugestões", "Virais"]],
  ["Criar", [], ["Copywriting", "Carrossel", "Vídeo", "Sites"]],
  ["Publicar", [], ["Resultados", "Experimentos", "Reaproveitar"]],
  ["Vender", ["leads", "clientes", "produtos"], ["Comentários", "Campanhas"]],
  ["Medir", ["relatorios"], ["Financeiro", "Feedback"]],
  ["Ajustes", ["usuarios", "config"], ["Integrações", "Suporte", "Cadastros"]],
];
function currentRoute() { const r = location.hash.replace(/^#\/?/, "") || "home"; return ROUTES[r] && (!ROUTES[r].owner || isOwner()) ? r : "home"; }

// ---------- telas de entrada ----------
function renderAuth(mode = "entrar", msg = "") {
  root.innerHTML = `
  <div class="auth">
    <div class="brandline">Stein Technology · Agent Content</div>
    <h1>${mode === "entrar" ? "Entrar no Agent Content" : "Criar a tua conta"}</h1>
    <p class="muted">${mode === "entrar" ? "Teu caderno de conteúdo, CRM de leads e painel de vendas num lugar só." : "Programa piloto: 10 vagas, 6 meses de uso gratuito. A conta fica aguardando até o Denis liberar a tua vaga."}</p>
    <div class="tabs"><button data-mode="entrar" class="${mode === "entrar" ? "on" : ""}">Entrar</button><button data-mode="cadastro" class="${mode === "cadastro" ? "on" : ""}">Criar conta</button></div>
    <form id="authForm" class="card" novalidate>
      ${mode === "cadastro" ? `<label class="f" for="aName">Teu nome</label><input type="text" id="aName" autocomplete="name" required />` : ""}
      <label class="f" for="aEmail">E-mail</label><input type="email" id="aEmail" autocomplete="email" required />
      <label class="f" for="aPass">Senha</label><input type="password" id="aPass" autocomplete="${mode === "entrar" ? "current-password" : "new-password"}" required />
      ${mode === "cadastro" ? `
        <div class="legal"><strong>Termos do Programa Piloto Agent Content — v${TERMS_VERSION}</strong><br>
        Confidencialidade por 5 anos sobre telas, funções e materiais do piloto; proibição de copiar ou criar ferramenta semelhante; não concorrência durante o piloto e por 24 meses após; uso gratuito por 6 meses a partir da liberação do acesso. Teus dados de conta e o que tu cadastrares ficam no banco da Stein Technology, em servidores em São Paulo, separados por cliente; fornecedores de hospedagem, banco de dados e IA tratam os dados só em nome da Stein Technology. Podes pedir acesso, correção ou exclusão dos teus dados a qualquer momento. <a href="/pilotos/#aceitar" target="_blank" rel="noopener">Ler o termo completo</a>.</div>
        <label class="check"><input type="checkbox" id="tConf" /> <span>Aceito o termo de confidencialidade</span></label>
        <label class="check"><input type="checkbox" id="tComp" /> <span>Aceito o termo de não concorrência e de não cópia</span></label>
        <label class="check"><input type="checkbox" id="tPriv" /> <span>Aceito o termo de privacidade</span></label>
        <label class="check"><input type="checkbox" id="tMkt" /> <span>Aceito receber novidades por e-mail <span class="muted">(opcional)</span></span></label>` : ""}
      <div id="authMsg">${msg}</div>
      <button class="btn primary block" style="margin-top:16px" type="submit">${mode === "entrar" ? "Entrar" : "Criar conta"}</button>
      ${mode === "entrar" ? `<button class="btn ghost block" style="margin-top:10px" type="button" id="forgot">Esqueci a senha</button>` : ""}
    </form>
    <p class="small muted" style="margin-top:18px">Nada publica sem a tua confirmação. <a href="/">Conhecer o Agent Content</a></p>
  </div>`;
  $$(".tabs button").forEach((b) => b.onclick = () => renderAuth(b.dataset.mode));
  const say = (html) => { $("#authMsg").innerHTML = html; };
  $("#forgot")?.addEventListener("click", async () => {
    const email = $("#aEmail").value.trim();
    if (!email) return say(`<div class="err-box">Escreve teu e-mail primeiro.</div>`);
    const { error } = await sb.auth.resetPasswordForEmail(email, { redirectTo: location.origin + "/app/" });
    say(error ? `<div class="err-box">${esc(friendlyError(error))}</div>` : `<div class="ok-box">Se o e-mail tiver conta, chega um link para criar uma senha nova.</div>`);
  });
  $("#authForm").onsubmit = async (e) => {
    e.preventDefault();
    const email = $("#aEmail").value.trim(), password = $("#aPass").value;
    if (!email || !password) return say(`<div class="err-box">Preenche e-mail e senha.</div>`);
    const btn = e.submitter || $("#authForm button[type=submit]"); btn.disabled = true;
    try {
      if (mode === "entrar") {
        const { error } = await sb.auth.signInWithPassword({ email, password });
        if (error) throw error;
      } else {
        const name = $("#aName").value.trim();
        if (!name) throw new Error("Escreve teu nome.");
        if (!$("#tConf").checked || !$("#tComp").checked || !$("#tPriv").checked) throw new Error("Marca os três aceites obrigatórios.");
        const accepted = { version: TERMS_VERSION, confidencialidade: true, nao_concorrencia: true, privacidade: true, marketing: $("#tMkt").checked, at: new Date().toISOString() };
        const { data, error } = await sb.auth.signUp({ email, password, options: { data: { name, terms_accepted: accepted }, emailRedirectTo: location.origin + "/app/" } });
        if (error) throw error;
        if (data.user && Array.isArray(data.user.identities) && data.user.identities.length === 0) {
          throw new Error("Esse e-mail já tem conta na Stein Technology (o login é o mesmo do LeadGen). Usa “Entrar” com a senha que tu já tens, ou “Esqueci a senha” para criar uma nova.");
        }
        if (!data.session) { renderAuth("entrar", `<div class="ok-box">Conta criada. Confirma o teu e-mail pelo link que enviamos e depois entra aqui.</div>`); return; }
      }
    } catch (err) { say(`<div class="err-box">${esc(friendlyError(err))}</div>`); btn.disabled = false; }
  };
}

function renderWaiting() {
  root.innerHTML = `
  <div class="auth">
    <div class="brandline">Stein Technology · Agent Content</div>
    <h1>Tua vaga está pedida</h1>
    <p class="muted">Olá, ${esc(state.me.name)}. A tua conta foi criada e está aguardando a liberação do Denis. Os pilotos recebem acesso a partir de 16/12. Assim que ele liberar, é só entrar de novo por aqui.</p>
    <a class="btn primary block" style="margin-top:18px" href="https://wa.me/5551986535231?text=${encodeURIComponent("Oi Denis! Criei minha conta no Agent Content (" + state.me.email + ") e estou aguardando a liberação da vaga de piloto.")}" target="_blank" rel="noopener">Avisar o Denis no WhatsApp</a>
    <button class="btn ghost block" style="margin-top:10px" id="out">Sair</button>
  </div>`;
  $("#out").onclick = () => sb.auth.signOut();
}

// ---------- casca do app ----------
function shell(routeKey, innerHtml) {
  const r = ROUTES[routeKey];
  root.innerHTML = `
  <div class="topbar"><button class="iconbtn" id="openMenu" aria-label="Abrir menu">☰</button><div class="brand">Agent Content | ${esc(state.me.brand_name || state.me.name)}</div><button class="iconbtn" id="logout" title="Sair" aria-label="Sair">⎋</button></div>
  <div class="drawer-bg" id="drawerBg"></div>
  <nav class="drawer" id="drawer" aria-label="Menu">
    <div class="drawer-head"><h2>Menu</h2><button class="x" id="closeMenu" aria-label="Fechar menu">✕</button></div>
    ${MENU.map(([g, keys, soon]) => {
      const visible = keys.filter((k) => !ROUTES[k].owner || isOwner());
      return `<div class="group ${visible.includes(routeKey) ? "open" : ""}"><button type="button">${esc(g)} <span>▾</span></button><div class="items">
        ${visible.map((k) => `<a href="#/${k}" class="${k === routeKey ? "on" : ""}">${esc(ROUTES[k].label)}</a>`).join("")}
        ${(soon || []).map((s) => `<span class="soon">${esc(s)} · em breve</span>`).join("")}
      </div></div>`;
    }).join("")}
  </nav>
  <main class="page">
    <div class="crumb"><button class="menu-dot" id="openMenu2" aria-label="Abrir menu">☰</button><span>${esc(r.group)} › <strong>${esc(r.label)}</strong></span></div>
    ${innerHtml}
  </main>`;
  const open = (v) => { $("#drawer").classList.toggle("open", v); $("#drawerBg").classList.toggle("open", v); };
  $("#openMenu").onclick = () => open(true); $("#openMenu2").onclick = () => open(true);
  $("#closeMenu").onclick = () => open(false); $("#drawerBg").onclick = () => open(false);
  $$(".group > button").forEach((b) => b.onclick = () => b.parentElement.classList.toggle("open"));
  $$(".drawer a").forEach((a) => a.onclick = () => open(false));
  $("#logout").onclick = () => sb.auth.signOut();
}
function loadingShell(routeKey) { shell(routeKey, `<div class="empty">Carregando…</div>`); }
function errorShell(routeKey, err) { shell(routeKey, `<div class="err-box">${esc(friendlyError(err))}</div>`); }

// ---------- modal ----------
function modal(html, onMount) {
  const bg = document.createElement("div"); bg.className = "modal-bg";
  bg.innerHTML = `<div class="modal" role="dialog" aria-modal="true">${html}</div>`;
  document.body.appendChild(bg);
  const close = () => bg.remove();
  bg.addEventListener("click", (e) => { if (e.target === bg) close(); });
  onMount?.(bg.querySelector(".modal"), close);
  return close;
}

// ---------- Painel ----------
async function renderHome() {
  loadingShell("home");
  try {
    const [mon, sun] = weekRange();
    const posts = await q(sb.from("posts").select("id,status,planned_date,title,planned_time,channel").gte("planned_date", mon).lte("planned_date", sun));
    const leads = await q(sb.from("leads").select("stage,stage_changed_at"));
    const today = new Date().toISOString().slice(0, 10);
    const next = (await q(sb.from("posts").select("id,title,planned_date,planned_time,status,channel").gte("planned_date", today).in("status", ["ideia", "rascunho", "pronto"]).order("planned_date").order("planned_time").limit(5)));
    const count = (s) => posts.filter((p) => p.status === s).length;
    const funnel = ["Novo", "Chamado no PV", "Em conversa", "Proposta", "Cliente"].map((s) => [s, leads.filter((l) => l.stage === s).length]);
    const nudge = leads.filter(needsNudge).length;
    shell("home", `
      <h1>Teu próximo post começa aqui</h1>
      <p class="muted">Guarda ideias, testa ganchos e transforma o que funcionou em novos posts.</p>
      <div class="card stats">
        <div><div class="n">${posts.length}</div><div class="muted small">planejados</div></div>
        <div><div class="n">${count("pronto")}</div><div class="muted small">prontos</div></div>
        <div><div class="n">${count("publicado")}</div><div class="muted small">publicados</div></div>
        <div><div class="small muted">semana<br>${fmtDate(mon).slice(0, 5)} – ${fmtDate(sun).slice(0, 5)}</div></div>
      </div>
      <div class="card"><div class="between"><h3>Próximos posts</h3><a class="btn ghost" href="#/agenda">Ver agenda</a></div>
        <div class="list">${next.length ? next.map((p) => `<div class="item"><div><div class="t">${esc(p.title)}</div><div class="s">${fmtDate(p.planned_date)} ${esc(p.planned_time || "")} · ${esc(p.channel)} · ${STATUS_LABEL[p.status]}</div></div></div>`).join("") : `<div class="empty">Nenhum post planejado ainda.</div>`}</div>
      </div>
      <div class="card"><div class="between"><h3>Funil de leads</h3><a class="btn ghost" href="#/leads">Ver leads</a></div>
        <div class="row" style="margin-top:12px">${funnel.map(([s, n]) => `<span class="chip gray">${esc(s)} ${n}</span>`).join("")}</div>
        ${nudge ? `<div class="info-box">${nudge} ${nudge === 1 ? "lead precisa" : "leads precisam"} de um cutucão.</div>` : ""}
      </div>
      <div class="card"><h3>Seguidores rumo à meta</h3><p class="muted small">Threads: — · Instagram: — <br>Os números aparecem quando a integração com a Meta estiver ligada ou quando tu registrares em Relatórios.</p></div>
      <button class="btn primary fab" id="newPost">+ Novo post</button>`);
    $("#newPost").onclick = () => openPostEditor(null, renderHome);
  } catch (e) { errorShell("home", e); }
}

// ---------- Agenda + editor ----------
let agendaFilter = "ativos";
async function renderAgenda() {
  loadingShell("agenda");
  try {
    let qy = sb.from("posts").select("*").order("planned_date", { ascending: true, nullsFirst: false }).order("planned_time");
    if (agendaFilter === "ativos") qy = qy.in("status", ["ideia", "rascunho", "pronto"]);
    else if (agendaFilter !== "todos") qy = qy.eq("status", agendaFilter);
    const posts = await q(qy);
    shell("agenda", `
      <div class="between"><h1>Agenda</h1></div>
      <p class="muted">Ideia → Rascunho → Pronto → Publicado. Âncora diária às 12:15. Máximo de 3 posts planejados por dia.</p>
      <div class="tabs">${[["ativos", "Em andamento"], ["pronto", "Prontos"], ["publicado", "Publicados"], ["adiado", "Adiados"], ["todos", "Todos"]].map(([k, l]) => `<button data-f="${k}" class="${agendaFilter === k ? "on" : ""}">${l}</button>`).join("")}</div>
      <div class="card"><div class="list">${posts.length ? posts.map(postRow).join("") : `<div class="empty">Nada aqui ainda. Toca em “+ Novo post”.</div>`}</div></div>
      <button class="btn primary fab" id="newPost">+ Novo post</button>`);
    $$(".tabs button").forEach((b) => b.onclick = () => { agendaFilter = b.dataset.f; renderAgenda(); });
    $("#newPost").onclick = () => openPostEditor(null, renderAgenda);
    $$("[data-post]").forEach((el) => el.onclick = () => openPostEditor(posts.find((p) => p.id === el.dataset.post), renderAgenda));
  } catch (e) { errorShell("agenda", e); }
}
function readableId(p) { if (!p.planned_date) return ""; const d = p.planned_date.replaceAll("-", ""); const t = (p.planned_time || "0000").replace(":", "").padEnd(4, "0"); return `${p.channel === "instagram" ? "IG" : "TH"}-${d}-${t}`; }
function thermo(level) {
  if (!level) return `<span class="chip gray">Sem avaliação</span>`;
  const name = { ruim: "Ruim", bom: "Bom", excelente: "Excelente" }[level];
  return `<span class="thermo ${level}"><span class="bar"><i></i><i></i><i></i></span>${name}${level === "ruim" ? " 🔒" : ""}</span>`;
}
function postRow(p) {
  const hand = p.needs_experience && !p.experience_confirmed ? " · ✋ pendente" : "";
  return `<div class="item" data-post="${p.id}" style="cursor:pointer"><div><div class="t">${esc(p.title)}</div>
    <div class="s">${fmtDate(p.planned_date)} ${esc(p.planned_time || "")} · ${esc(p.channel)} · ${STATUS_LABEL[p.status]}${hand} <span class="mono">${readableId(p)}</span></div></div>
    <div>${thermo(p.eval_level)}</div></div>`;
}
function openPostEditor(post, after) {
  const p = post || { channel: "threads", status: "rascunho", planned_time: "12:15", planned_date: new Date().toISOString().slice(0, 10), thread_parts: [], pillar: "", title: "", hook: "", cta: "", cta_keyword: "", needs_experience: false, experience_confirmed: false, notes: "" };
  const parts = (p.thread_parts?.length ? p.thread_parts : (p.body ? p.body.split("\n\n") : [])).join("\n\n");
  modal(`
    <div class="between"><h2>${post ? "Editar post" : "Novo post"}</h2>${post ? thermo(p.eval_level) : ""}</div>
    ${post ? `<p class="small muted mono">${readableId(p)}</p>` : ""}
    <div class="row"><div style="flex:1 1 160px"><label class="f">Canal</label><select id="pChannel"><option value="threads">Threads</option><option value="instagram">Instagram</option></select></div>
      <div style="flex:1 1 160px"><label class="f">Status</label><select id="pStatus">${POST_STATUS.map((s) => `<option value="${s}">${STATUS_LABEL[s]}</option>`).join("")}</select></div></div>
    <label class="f">Título interno (não é publicado)</label><input type="text" id="pTitle" value="${esc(p.title)}" />
    <label class="f">Gancho (primeira linha)</label><textarea id="pHook" style="min-height:60px">${esc(p.hook)}</textarea><div class="counter" id="cHook"></div>
    <label class="f">Meio do post <span class="muted">(no Threads, cada parte do fio separada por uma linha em branco; sem o gancho e sem o CTA)</span></label><textarea id="pParts" style="min-height:140px">${esc(parts)}</textarea><div class="counter" id="cParts"></div>
    <label class="f">CTA</label><textarea id="pCta" style="min-height:60px" placeholder="Comenta PALAVRA que eu te chamo e…">${esc(p.cta)}</textarea>
    <div class="row"><div style="flex:1 1 160px"><label class="f">Palavra-chave</label><input type="text" id="pKey" value="${esc(p.cta_keyword || "")}" /></div>
      <div style="flex:1 1 160px"><label class="f">Pilar</label><input type="text" id="pPillar" value="${esc(p.pillar)}" placeholder="Ex.: Varejo e software" /></div></div>
    <div class="row"><div style="flex:1 1 160px"><label class="f">Data</label><input type="date" id="pDate" value="${esc(p.planned_date || "")}" /></div>
      <div style="flex:1 1 160px"><label class="f">Hora</label><input type="time" id="pTime" value="${esc(p.planned_time || "")}" /></div></div>
    <label class="check"><input type="checkbox" id="pNeeds" ${p.needs_experience ? "checked" : ""} /> <span>✋ Depende de experiência real minha</span></label>
    <label class="check"><input type="checkbox" id="pConf" ${p.experience_confirmed ? "checked" : ""} /> <span>Confirmado por mim</span></label>
    <label class="f">Notas</label><textarea id="pNotes" style="min-height:60px">${esc(p.notes || "")}</textarea>
    <div class="info-box">O termômetro (Ruim, Bom, Excelente) entra com o avaliador de IA. Até lá, post sem avaliação fica como rascunho ou pronto e não pode ser marcado como publicado.</div>
    <div id="pMsg"></div>
    <div class="foot">
      <button class="btn primary" id="pSave">Salvar</button>
      <button class="btn ghost" id="pCopy">Copiar texto</button>
      ${post ? `<button class="btn danger" id="pDel">Excluir</button>` : ""}
      <button class="btn ghost" id="pClose">Fechar</button>
    </div>`, (m, close) => {
    $("#pChannel", m).value = p.channel; $("#pStatus", m).value = p.status;
    const limit = () => ($("#pChannel", m).value === "instagram" ? 2200 : 500);
    const partsArr = () => $("#pParts", m).value.split(/\n\s*\n/).map((s) => s.trim()).filter(Boolean);
    const refresh = () => {
      const L = limit(), hook = $("#pHook", m).value;
      const c1 = $("#cHook", m); c1.textContent = `${hook.length}/${L}`; c1.classList.toggle("over", hook.length > L);
      const arr = partsArr(); const c2 = $("#cParts", m);
      if ($("#pChannel", m).value === "threads") { const over = arr.filter((s) => s.length > 500).length; c2.textContent = `${arr.length} parte(s)` + (over ? ` · ${over} passa(m) de 500 caracteres` : ""); c2.classList.toggle("over", !!over); }
      else { const total = [hook, ...arr, $("#pCta", m).value].join("\n\n").length; c2.textContent = `${total}/2200 na legenda`; c2.classList.toggle("over", total > 2200); }
    };
    ["#pHook", "#pParts", "#pCta", "#pChannel"].forEach((s) => $(s, m).addEventListener("input", refresh)); refresh();
    $("#pClose", m).onclick = close;
    $("#pCopy", m).onclick = async () => {
      const cta = $("#pCta", m).value.trim(); const arr = partsArr();
      const last = arr[arr.length - 1] || "";
      const text = [$("#pHook", m).value.trim(), ...arr, last.endsWith(cta) ? "" : cta].filter(Boolean).join("\n\n");
      try { await navigator.clipboard.writeText(text); toast("Texto copiado."); } catch { toast("Não deu para copiar neste navegador."); }
    };
    $("#pDel", m)?.addEventListener("click", async () => {
      if (!confirm("Excluir este post?")) return;
      try { await q(sb.from("posts").delete().eq("id", post.id)); close(); toast("Post excluído."); after(); } catch (e) { $("#pMsg", m).innerHTML = `<div class="err-box">${esc(friendlyError(e))}</div>`; }
    });
    $("#pSave", m).onclick = async () => {
      const arr = partsArr();
      const row = {
        channel: $("#pChannel", m).value, status: $("#pStatus", m).value, title: $("#pTitle", m).value.trim(),
        hook: $("#pHook", m).value.trim(), thread_parts: arr, body: arr.join("\n\n"), cta: $("#pCta", m).value.trim(),
        cta_keyword: $("#pKey", m).value.trim().toUpperCase() || null, pillar: $("#pPillar", m).value.trim(),
        planned_date: $("#pDate", m).value || null, planned_time: $("#pTime", m).value || null,
        needs_experience: $("#pNeeds", m).checked, experience_confirmed: $("#pNeeds", m).checked && $("#pConf", m).checked,
        notes: $("#pNotes", m).value,
      };
      if (!row.title || !row.hook || !row.pillar) { $("#pMsg", m).innerHTML = `<div class="err-box">Preenche título, gancho e pilar.</div>`; return; }
      if (row.planned_date) {
        const same = await q(sb.from("posts").select("id").eq("planned_date", row.planned_date).in("status", ["ideia", "rascunho", "pronto"]));
        if (same.filter((x) => x.id !== post?.id).length >= 3 && ["ideia", "rascunho", "pronto"].includes(row.status)) { $("#pMsg", m).innerHTML = `<div class="err-box">Já tem 3 posts planejados nesse dia. Escolhe outra data.</div>`; return; }
      }
      try {
        if (post) await q(sb.from("posts").update(row).eq("id", post.id));
        else await q(sb.from("posts").insert({ ...row, user_id: state.me.id, origin: "manual" }));
        close(); toast("Post salvo."); after();
      } catch (e) { $("#pMsg", m).innerHTML = `<div class="err-box">${esc(friendlyError(e))}</div>`; }
    };
  });
}

// ---------- Leads ----------
let leadsView = "fila";
function needsNudge(l) {
  const d = daysSince(l.stage_changed_at);
  return (["Chamado no PV", "Respondeu", "Em conversa"].includes(l.stage) && d >= NUDGE_DAYS) || (l.stage === "Comentou" && d >= NUDGE_DAYS);
}
async function renderLeads() {
  loadingShell("leads");
  try {
    const leads = await q(sb.from("leads").select("*").order("created_at", { ascending: true }));
    const untouched = (l) => l.stage === "Novo" && l.created_at === l.stage_changed_at;
    let list = leads;
    if (leadsView === "fila") list = [...leads.filter(untouched), ...leads.filter((l) => !untouched(l)).sort((a, b) => new Date(a.stage_changed_at) - new Date(b.stage_changed_at))];
    if (leadsView === "cutucar") list = leads.filter(needsNudge);
    if (STAGES.includes(leadsView)) list = leads.filter((l) => l.stage === leadsView);
    const counts = Object.fromEntries(STAGES.map((s) => [s, leads.filter((l) => l.stage === s).length]));
    shell("leads", `
      <h1>Leads</h1>
      <p class="muted">Quem comentou nos posts e quem chamou — ou foi chamado — no PV. Post → comentário → PV, tudo num lugar só.</p>
      <div class="tabs">
        <button data-v="fila" class="${leadsView === "fila" ? "on" : ""}">Fila de trabalho</button>
        <button data-v="cutucar" class="${leadsView === "cutucar" ? "on" : ""}">Precisa cutucar (${leads.filter(needsNudge).length})</button>
        ${STAGES.map((s) => `<button data-v="${esc(s)}" class="${leadsView === s ? "on" : ""}">${esc(s)} ${counts[s]}</button>`).join("")}
      </div>
      <div class="card"><div class="between"><span class="muted small">${list.length} lead(s)</span><button class="btn ghost" id="csv">Exportar CSV</button></div>
        <div class="list">${list.length ? list.map(leadRow).join("") : `<div class="empty">Nenhum lead aqui.</div>`}</div></div>
      <button class="btn primary fab" id="newLead">+ Novo lead</button>`);
    $$(".tabs button").forEach((b) => b.onclick = () => { leadsView = b.dataset.v; renderLeads(); });
    $("#newLead").onclick = () => openLeadEditor(null);
    $$("[data-lead]").forEach((el) => el.onclick = () => openLeadEditor(leads.find((l) => l.id === el.dataset.lead)));
    $("#csv").onclick = () => exportCsv(list);
  } catch (e) { errorShell("leads", e); }
}
function leadRow(l) {
  const nudge = needsNudge(l) ? ` <span class="chip warn">parado há ${daysSince(l.stage_changed_at)} dias</span>` : "";
  return `<div class="item" data-lead="${l.id}" style="cursor:pointer"><div><div class="t">${esc(l.business)}${nudge}</div>
    <div class="s">${dash(l.person)} · ${dash(l.handle || l.phone)} · origem: ${esc(l.origin)}</div></div><div><span class="chip gray">${esc(l.stage)}</span></div></div>`;
}
function nudgeText(l) {
  const first = (l.person || "").split(" ")[0] || "tudo bem";
  return `Oi, ${first}! Passando pra retomar nossa conversa sobre ${l.business}. Faz sentido a gente marcar 15 minutos esta semana pra eu te mostrar como ficaria no teu caso?`;
}
function openLeadEditor(lead) {
  const l = lead || { business: "", person: "", handle: "", phone: "", email: "", origin: "Comentário", stage: "Novo", notes: "", discard_reason: "" };
  modal(`
    <h2>${lead ? "Lead" : "Novo lead"}</h2>
    <label class="f">Negócio</label><input type="text" id="lBiz" value="${esc(l.business)}" />
    <div class="row"><div style="flex:1 1 160px"><label class="f">Pessoa</label><input type="text" id="lPerson" value="${esc(l.person || "")}" /></div>
      <div style="flex:1 1 160px"><label class="f">@ no Threads ou Instagram</label><input type="text" id="lHandle" value="${esc(l.handle || "")}" /></div></div>
    <div class="row"><div style="flex:1 1 160px"><label class="f">Telefone</label><input type="tel" id="lPhone" value="${esc(l.phone || "")}" /></div>
      <div style="flex:1 1 160px"><label class="f">E-mail</label><input type="email" id="lEmail" value="${esc(l.email || "")}" /></div></div>
    <div class="row"><div style="flex:1 1 160px"><label class="f">Origem</label><input type="text" id="lOrigin" value="${esc(l.origin)}" /></div>
      <div style="flex:1 1 160px"><label class="f">Estágio</label><select id="lStage">${STAGES.map((s) => `<option>${esc(s)}</option>`).join("")}</select></div></div>
    <div id="discardWrap"><label class="f">Motivo do descarte</label><input type="text" id="lDiscard" value="${esc(l.discard_reason || "")}" /></div>
    <label class="f">Notas</label><textarea id="lNotes">${esc(l.notes || "")}</textarea>
    ${lead && needsNudge(lead) ? `<div class="info-box"><strong>Precisa cutucar.</strong> Texto pronto:<br><span id="nudge">${esc(nudgeText(lead))}</span></div>` : ""}
    <div id="lMsg"></div>
    <div class="foot">
      <button class="btn primary" id="lSave">Salvar</button>
      ${lead?.handle ? `<a class="btn ghost" target="_blank" rel="noopener" href="https://www.threads.net/@${encodeURIComponent(lead.handle.replace(/^@/, ""))}">Abrir perfil</a>` : ""}
      ${lead?.phone ? `<a class="btn ghost" href="sms:${encodeURIComponent(lead.phone)}?body=${encodeURIComponent(nudgeText(lead))}">SMS</a>` : ""}
      ${lead && needsNudge(lead) ? `<button class="btn ghost" id="lCopy">Copiar cutucão</button>` : ""}
      ${lead ? `<button class="btn danger" id="lDel">Excluir</button>` : ""}
      <button class="btn ghost" id="lClose">Fechar</button>
    </div>`, (m, close) => {
    $("#lStage", m).value = l.stage;
    const sync = () => { $("#discardWrap", m).style.display = $("#lStage", m).value === "Descartado" ? "" : "none"; };
    $("#lStage", m).onchange = sync; sync();
    $("#lClose", m).onclick = close;
    $("#lCopy", m)?.addEventListener("click", async () => { try { await navigator.clipboard.writeText(nudgeText(lead)); toast("Texto copiado."); } catch { toast("Não deu para copiar."); } });
    $("#lDel", m)?.addEventListener("click", async () => {
      if (!confirm("Excluir este lead?")) return;
      try { await q(sb.from("leads").delete().eq("id", lead.id)); close(); toast("Lead excluído."); renderLeads(); } catch (e) { $("#lMsg", m).innerHTML = `<div class="err-box">${esc(friendlyError(e))}</div>`; }
    });
    $("#lSave", m).onclick = async () => {
      const row = { business: $("#lBiz", m).value.trim(), person: $("#lPerson", m).value.trim() || null, handle: $("#lHandle", m).value.trim() || null,
        phone: $("#lPhone", m).value.trim() || null, email: $("#lEmail", m).value.trim() || null, origin: $("#lOrigin", m).value.trim() || "Comentário",
        stage: $("#lStage", m).value, notes: $("#lNotes", m).value, discard_reason: $("#lStage", m).value === "Descartado" ? ($("#lDiscard", m).value.trim() || null) : null };
      if (!row.business) { $("#lMsg", m).innerHTML = `<div class="err-box">Preenche o negócio.</div>`; return; }
      if (row.stage === "Descartado" && !row.discard_reason) { $("#lMsg", m).innerHTML = `<div class="err-box">Escreve o motivo do descarte.</div>`; return; }
      try {
        if (lead) await q(sb.from("leads").update(row).eq("id", lead.id));
        else await q(sb.from("leads").insert({ ...row, user_id: state.me.id, first_contact_date: new Date().toISOString().slice(0, 10) }));
        if (row.stage === "Cliente" && lead?.stage !== "Cliente") {
          await q(sb.from("clients").insert({ user_id: state.me.id, name: row.person || row.business, business: row.business, whatsapp: row.phone, email: row.email, start_date: new Date().toISOString().slice(0, 10) }));
          toast("Lead virou cliente: registro criado em Clientes.");
        } else toast("Lead salvo.");
        close(); renderLeads();
      } catch (e) { $("#lMsg", m).innerHTML = `<div class="err-box">${esc(friendlyError(e))}</div>`; }
    };
  });
}
function exportCsv(list) {
  const cols = ["business", "person", "handle", "phone", "email", "origin", "stage", "first_contact_date", "notes"];
  const cell = (v) => `"${String(v ?? "").replaceAll('"', '""')}"`;
  const csv = [cols.join(";"), ...list.map((l) => cols.map((c) => cell(l[c])).join(";"))].join("\n");
  const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob(["﻿" + csv], { type: "text/csv" })); a.download = `leads-${new Date().toISOString().slice(0, 10)}.csv`; a.click();
}

// ---------- Clientes ----------
async function renderClientes() {
  loadingShell("clientes");
  try {
    const rows = await q(sb.from("clients").select("*").order("created_at", { ascending: false }));
    shell("clientes", `
      <h1>Clientes</h1><p class="muted">Lead que chega a Cliente cria o registro aqui automaticamente.</p>
      <div class="card"><div class="list">${rows.length ? rows.map((c) => `<div class="item" data-c="${c.id}" style="cursor:pointer"><div><div class="t">${esc(c.name)}</div><div class="s">${dash(c.business)} · ${dash(c.whatsapp || c.email)} · desde ${fmtDate(c.start_date)}</div></div>
        <div><span class="chip ${c.status === "Ativo" ? "ok" : c.status === "Piloto" ? "" : "gray"}">${esc(c.status)}</span><div class="s" style="text-align:right">${c.agreed_value ? "R$ " + Number(c.agreed_value).toLocaleString("pt-BR") : "sob consulta"}</div></div></div>`).join("") : `<div class="empty">Nenhum cliente ainda.</div>`}</div></div>
      <button class="btn primary fab" id="newC">+ Novo cliente</button>`);
    $("#newC").onclick = () => openClientEditor(null);
    $$("[data-c]").forEach((el) => el.onclick = () => openClientEditor(rows.find((r) => r.id === el.dataset.c)));
  } catch (e) { errorShell("clientes", e); }
}
function openClientEditor(c) {
  const v = c || { name: "", business: "", whatsapp: "", email: "", start_date: new Date().toISOString().slice(0, 10), status: "Em implantação", agreed_value: null, notes: "" };
  modal(`<h2>${c ? "Cliente" : "Novo cliente"}</h2>
    <label class="f">Nome</label><input type="text" id="cName" value="${esc(v.name)}" />
    <label class="f">Negócio / perfil</label><input type="text" id="cBiz" value="${esc(v.business || "")}" />
    <div class="row"><div style="flex:1 1 160px"><label class="f">WhatsApp</label><input type="tel" id="cWa" value="${esc(v.whatsapp || "")}" /></div><div style="flex:1 1 160px"><label class="f">E-mail</label><input type="email" id="cEmail" value="${esc(v.email || "")}" /></div></div>
    <div class="row"><div style="flex:1 1 160px"><label class="f">Início</label><input type="date" id="cStart" value="${esc(v.start_date || "")}" /></div><div style="flex:1 1 160px"><label class="f">Status</label><select id="cStatus">${CLIENT_STATUS.map((s) => `<option>${esc(s)}</option>`).join("")}</select></div></div>
    <label class="f">Valor combinado (R$) <span class="muted">— vazio = sob consulta</span></label><input type="number" step="0.01" id="cVal" value="${esc(v.agreed_value ?? "")}" />
    <label class="f">Notas</label><textarea id="cNotes">${esc(v.notes || "")}</textarea>
    <div id="cMsg"></div>
    <div class="foot"><button class="btn primary" id="cSave">Salvar</button>${c ? `<button class="btn danger" id="cDel">Excluir</button>` : ""}<button class="btn ghost" id="cClose">Fechar</button></div>`, (m, close) => {
    $("#cStatus", m).value = v.status; $("#cClose", m).onclick = close;
    $("#cDel", m)?.addEventListener("click", async () => { if (!confirm("Excluir este cliente?")) return; try { await q(sb.from("clients").delete().eq("id", c.id)); close(); renderClientes(); } catch (e) { $("#cMsg", m).innerHTML = `<div class="err-box">${esc(friendlyError(e))}</div>`; } });
    $("#cSave", m).onclick = async () => {
      const row = { name: $("#cName", m).value.trim(), business: $("#cBiz", m).value.trim() || null, whatsapp: $("#cWa", m).value.trim() || null, email: $("#cEmail", m).value.trim() || null,
        start_date: $("#cStart", m).value || null, status: $("#cStatus", m).value, agreed_value: $("#cVal", m).value ? Number($("#cVal", m).value) : null, notes: $("#cNotes", m).value };
      if (!row.name) { $("#cMsg", m).innerHTML = `<div class="err-box">Preenche o nome.</div>`; return; }
      try { if (c) await q(sb.from("clients").update(row).eq("id", c.id)); else await q(sb.from("clients").insert({ ...row, user_id: state.me.id })); close(); toast("Cliente salvo."); renderClientes(); }
      catch (e) { $("#cMsg", m).innerHTML = `<div class="err-box">${esc(friendlyError(e))}</div>`; }
    };
  });
}

// ---------- Produtos ----------
async function renderProdutos() {
  loadingShell("produtos");
  try {
    const rows = await q(sb.from("products").select("*").order("name"));
    shell("produtos", `<h1>Produtos e Serviços</h1><p class="muted">O catálogo que os teus posts e leads vendem.</p>
      <div class="card"><div class="list">${rows.length ? rows.map((r) => `<div class="item" data-p="${r.id}" style="cursor:pointer"><div><div class="t">${esc(r.name)}</div><div class="s">${esc(r.type)} · ${dash(r.category)}</div></div><div><span class="chip ${r.active ? "ok" : "gray"}">${r.active ? "Ativo" : "Inativo"}</span><div class="s" style="text-align:right">${r.price != null ? "R$ " + Number(r.price).toLocaleString("pt-BR") : "—"}</div></div></div>`).join("") : `<div class="empty">Nenhum produto ou serviço ainda.</div>`}</div></div>
      <button class="btn primary fab" id="newP">+ Novo</button>`);
    const edit = (r) => modal(`<h2>${r ? "Editar" : "Novo produto ou serviço"}</h2>
      <label class="f">Nome</label><input type="text" id="xName" value="${esc(r?.name || "")}" />
      <div class="row"><div style="flex:1 1 160px"><label class="f">Tipo</label><select id="xType"><option>Serviço</option><option>Produto</option></select></div><div style="flex:1 1 160px"><label class="f">Preço (R$)</label><input type="number" step="0.01" id="xPrice" value="${esc(r?.price ?? "")}" /></div></div>
      <label class="f">Categoria</label><input type="text" id="xCat" value="${esc(r?.category || "")}" />
      <label class="f">Descrição</label><textarea id="xDesc">${esc(r?.description || "")}</textarea>
      <label class="check"><input type="checkbox" id="xActive" ${r?.active !== false ? "checked" : ""} /> <span>Ativo</span></label><div id="xMsg"></div>
      <div class="foot"><button class="btn primary" id="xSave">Salvar</button>${r ? `<button class="btn danger" id="xDel">Excluir</button>` : ""}<button class="btn ghost" id="xClose">Fechar</button></div>`, (m, close) => {
      if (r) $("#xType", m).value = r.type; $("#xClose", m).onclick = close;
      $("#xDel", m)?.addEventListener("click", async () => { if (!confirm("Excluir?")) return; try { await q(sb.from("products").delete().eq("id", r.id)); close(); renderProdutos(); } catch (e) { $("#xMsg", m).innerHTML = `<div class="err-box">${esc(friendlyError(e))}</div>`; } });
      $("#xSave", m).onclick = async () => {
        const row = { name: $("#xName", m).value.trim(), type: $("#xType", m).value, price: $("#xPrice", m).value ? Number($("#xPrice", m).value) : null, category: $("#xCat", m).value.trim(), description: $("#xDesc", m).value, active: $("#xActive", m).checked };
        if (!row.name) { $("#xMsg", m).innerHTML = `<div class="err-box">Preenche o nome.</div>`; return; }
        try { if (r) await q(sb.from("products").update(row).eq("id", r.id)); else await q(sb.from("products").insert({ ...row, user_id: state.me.id })); close(); renderProdutos(); } catch (e) { $("#xMsg", m).innerHTML = `<div class="err-box">${esc(friendlyError(e))}</div>`; }
      };
    });
    $("#newP").onclick = () => edit(null);
    $$("[data-p]").forEach((el) => el.onclick = () => edit(rows.find((x) => x.id === el.dataset.p)));
  } catch (e) { errorShell("produtos", e); }
}

// ---------- Relatórios (registro manual até a integração) ----------
async function renderRelatorios() {
  loadingShell("relatorios");
  try {
    const rows = await q(sb.from("insight_days").select("*").order("day", { ascending: false }).limit(30));
    shell("relatorios", `<h1>Relatórios</h1><p class="muted">Só número real. Até a integração com a Meta, tu registras os números do dia aqui — e eles viram lastro para o avaliador. Campo vazio fica “—”, nunca zero.</p>
      <div class="card"><h3>Registrar o dia</h3>
        <div class="row"><div style="flex:1 1 140px"><label class="f">Dia</label><input type="date" id="rDay" value="${new Date().toISOString().slice(0, 10)}" /></div><div style="flex:1 1 140px"><label class="f">Canal</label><select id="rCh"><option value="threads">Threads</option><option value="instagram">Instagram</option></select></div></div>
        <div class="row">${[["rViews", "Views"], ["rLikes", "Curtidas"], ["rReplies", "Respostas"], ["rFollowers", "Seguidores"], ["rReached", "Accounts reached"], ["rClicks", "Cliques no link"]].map(([id, l]) => `<div style="flex:1 1 120px"><label class="f">${l}</label><input type="number" min="0" id="${id}" /></div>`).join("")}</div>
        <div id="rMsg"></div><button class="btn primary" style="margin-top:14px" id="rSave">Salvar</button></div>
      <div class="card"><h3>Últimos dias</h3><div style="overflow-x:auto"><table class="t"><tr><th>Dia</th><th>Canal</th><th>Views</th><th>Curtidas</th><th>Respostas</th><th>Seguidores</th><th>Accounts reached</th><th>Cliques</th></tr>
        ${rows.length ? rows.map((r) => `<tr><td>${fmtDate(r.day)}</td><td>${esc(r.channel)}</td><td>${dash(r.views)}</td><td>${dash(r.likes)}</td><td>${dash(r.replies)}</td><td>${dash(r.followers)}</td><td>${dash(r.accounts_reached)}</td><td>${dash(r.link_clicks)}</td></tr>`).join("") : `<tr><td colspan="8" class="muted">Nenhum dia registrado.</td></tr>`}</table></div></div>`);
    $("#rSave").onclick = async () => {
      const n = (id) => ($(id).value === "" ? null : Number($(id).value));
      const row = { user_id: state.me.id, day: $("#rDay").value, channel: $("#rCh").value, views: n("#rViews") ?? 0, likes: n("#rLikes") ?? 0, replies: n("#rReplies") ?? 0, followers: n("#rFollowers"), accounts_reached: n("#rReached"), link_clicks: n("#rClicks") };
      try { await q(sb.from("insight_days").upsert(row, { onConflict: "user_id,day,channel" })); toast("Dia registrado."); renderRelatorios(); } catch (e) { $("#rMsg").innerHTML = `<div class="err-box">${esc(friendlyError(e))}</div>`; }
    };
  } catch (e) { errorShell("relatorios", e); }
}

// ---------- Usuários (retaguarda do dono) ----------
async function renderUsuarios() {
  loadingShell("usuarios");
  try {
    const users = await q(sb.from("users").select("*").order("created_at", { ascending: false }));
    const consents = await q(sb.from("consent_records").select("user_id,terms_version,accepted_at"));
    const pilots = users.filter((u) => u.plan === "piloto").length;
    const planChip = { aguardando: "warn", piloto: "", pago: "ok", encerrado: "gray" };
    shell("usuarios", `<h1>Usuários e pilotos</h1><p class="muted">Quem se cadastra entra como “aguardando”. Tu liberas a vaga; o piloto ganha 6 meses grátis a partir da liberação.</p>
      <div class="card"><div class="between"><strong>Vagas de piloto</strong><span>${pilots}/${PILOT_LIMIT}</span></div>
        <div style="height:10px;background:var(--line);border-radius:6px;margin-top:10px;overflow:hidden"><div style="height:100%;width:${Math.min(100, pilots / PILOT_LIMIT * 100)}%;background:var(--blue)"></div></div></div>
      <div class="card"><div class="list">${users.map((u) => {
        const c = consents.filter((x) => x.user_id === u.id).sort((a, b) => b.accepted_at.localeCompare(a.accepted_at))[0];
        return `<div class="item"><div><div class="t">${esc(u.name)} ${u.role === "dono" ? `<span class="chip">dono</span>` : ""}</div><div class="s">${esc(u.email)} · cadastro ${fmtDate(u.created_at)} · termo ${c ? "v" + esc(c.terms_version) : "—"}${u.free_until ? " · grátis até " + fmtDate(u.free_until) : ""}</div></div>
          <div class="actions"><span class="chip ${planChip[u.plan] || "gray"}">${esc(u.plan)}</span>
          ${u.role !== "dono" && u.plan === "aguardando" ? `<button class="btn primary" data-pilot="${u.id}" ${pilots >= PILOT_LIMIT ? "disabled" : ""}>Liberar piloto</button>` : ""}
          ${u.role !== "dono" && ["piloto", "pago"].includes(u.plan) ? `<button class="btn ghost" data-end="${u.id}">Encerrar</button>` : ""}
          ${u.role !== "dono" && u.plan === "encerrado" ? `<button class="btn ghost" data-back="${u.id}">Voltar para aguardando</button>` : ""}</div></div>`;
      }).join("")}</div></div>`);
    const setPlan = async (id, plan) => { try { await q(sb.from("users").update({ plan }).eq("id", id)); toast("Atualizado."); renderUsuarios(); } catch (e) { toast(friendlyError(e)); } };
    $$("[data-pilot]").forEach((b) => b.onclick = () => setPlan(b.dataset.pilot, "piloto"));
    $$("[data-end]").forEach((b) => b.onclick = () => confirm("Encerrar o acesso deste usuário?") && setPlan(b.dataset.end, "encerrado"));
    $$("[data-back]").forEach((b) => b.onclick = () => setPlan(b.dataset.back, "aguardando"));
  } catch (e) { errorShell("usuarios", e); }
}

// ---------- Configurações ----------
async function renderConfig() {
  shell("config", `<h1>Configurações</h1>
    <div class="card"><h3>Perfil e marca</h3>
      <label class="f">Teu nome</label><input type="text" id="sName" value="${esc(state.me.name)}" />
      <label class="f">Nome da marca no topo (ex.: @deniss.tech)</label><input type="text" id="sBrand" value="${esc(state.me.brand_name || "")}" />
      <label class="f">Cor primária</label><input type="text" id="sColor" value="${esc(state.me.primary_color || "")}" placeholder="#1F5EFF" />
      <div id="sMsg"></div><button class="btn primary" style="margin-top:14px" id="sSave">Salvar</button></div>
    <div class="card"><h3>Conta</h3><p class="muted small">${esc(state.me.email)} · plano ${esc(state.me.plan)}${state.me.free_until ? " · grátis até " + fmtDate(state.me.free_until) : ""}</p>
      <p class="small muted">Para pedir acesso, correção ou exclusão dos teus dados, fala com o Denis pelo WhatsApp.</p></div>`);
  $("#sSave").onclick = async () => {
    const row = { name: $("#sName").value.trim() || state.me.name, brand_name: $("#sBrand").value.trim() || null, primary_color: $("#sColor").value.trim() || null };
    try { await q(sb.from("users").update(row).eq("id", state.me.id)); Object.assign(state.me, row); toast("Salvo."); renderConfig(); } catch (e) { $("#sMsg").innerHTML = `<div class="err-box">${esc(friendlyError(e))}</div>`; }
  };
}

// ---------- roteador ----------
async function render() {
  if (state.recovering) return renderNewPassword();
  if (!state.session) return renderAuth();
  try { if (!state.me) await loadMe(); }
  catch (e) { root.innerHTML = `<div class="auth"><h1>Não deu para abrir tua conta</h1><div class="err-box">${esc(friendlyError(e))}</div><button class="btn ghost block" style="margin-top:12px" id="out">Sair</button></div>`; $("#out").onclick = () => sb.auth.signOut(); return; }
  if (!hasAccess()) return renderWaiting();
  const r = currentRoute();
  ROUTES[r].render();
}
window.addEventListener("hashchange", render);
function renderNewPassword() {
  root.innerHTML = `
  <div class="auth">
    <div class="brandline">Stein Technology · Agent Content</div>
    <h1>Criar senha nova</h1>
    <form id="pwForm" class="card" novalidate>
      <label class="f" for="pw1">Senha nova</label><input type="password" id="pw1" autocomplete="new-password" />
      <label class="f" for="pw2">Repete a senha</label><input type="password" id="pw2" autocomplete="new-password" />
      <div id="pwMsg"></div>
      <button class="btn primary block" style="margin-top:16px" type="submit">Salvar senha</button>
    </form>
  </div>`;
  $("#pwForm").onsubmit = async (e) => {
    e.preventDefault();
    const a = $("#pw1").value, b = $("#pw2").value;
    if (a.length < 6) return ($("#pwMsg").innerHTML = `<div class="err-box">A senha precisa de pelo menos 6 caracteres.</div>`);
    if (a !== b) return ($("#pwMsg").innerHTML = `<div class="err-box">As duas senhas não são iguais.</div>`);
    const { error } = await sb.auth.updateUser({ password: a });
    if (error) return ($("#pwMsg").innerHTML = `<div class="err-box">${esc(friendlyError(error))}</div>`);
    state.recovering = false; toast("Senha salva."); history.replaceState(null, "", location.pathname); render();
  };
}
sb.auth.onAuthStateChange((event, session) => {
  if (event === "PASSWORD_RECOVERY") { state.session = session; state.recovering = true; renderNewPassword(); return; }
  const changed = session?.user?.id !== state.session?.user?.id;
  state.session = session;
  if (changed) { state.me = null; render(); }
});
const { data } = await sb.auth.getSession();
state.session = data.session;
render();

(function () {
  "use strict";

  var config = window.SUPABASE_CONFIG;
  var sessionKey = "campusLostFoundAdminSession";
  var categories = ["Elektroniki", "Dawati", "Vitabu", "Mavazi", "Vifaa vya kibinafsi", "Vingine"];

  function escapeHtml(value) {
    return String(value || "").replace(/[&<>"']/g, function (char) {
      return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[char];
    });
  }
  function iconFor(category) {
    var icons = {"Elektroniki":"📱","Dawati":"🎒","Vitabu":"📚","Mavazi":"👕","Vifaa vya kibinafsi":"🪪","Vingine":"🔑"};
    return icons[category] || "📦";
  }
  function formatDate(date) {
    if (!date) return "";
    var parts = date.slice(0, 10).split("-");
    return parts.length === 3 ? parts[2] + "/" + parts[1] + "/" + parts[0] : date;
  }
  function statusLabel(status) {
    return status === "lost" ? "Lost" : status === "found" ? "Found" : "Returned";
  }
  function getSession() {
    try { return JSON.parse(sessionStorage.getItem(sessionKey) || "null"); }
    catch (error) { sessionStorage.removeItem(sessionKey); return null; }
  }
  function saveSession(session) {
    if (session) sessionStorage.setItem(sessionKey, JSON.stringify(session));
    else sessionStorage.removeItem(sessionKey);
  }
  function notify(message, isError) {
    var box = document.querySelector(".toast");
    if (!box) {
      box = document.createElement("div");
      box.className = "toast";
      box.setAttribute("role", "status");
      document.body.appendChild(box);
    }
    box.textContent = message;
    box.style.background = isError ? "#9d3f37" : "";
    box.classList.add("show");
    window.setTimeout(function () { box.classList.remove("show"); }, 4000);
  }
  function menuSetup() {
    var button = document.querySelector(".menu-button");
    var nav = document.querySelector(".nav-links");
    if (button && nav) button.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      button.setAttribute("aria-expanded", String(open));
    });
  }
  async function request(path, options) {
    if (!config || !config.url || !config.publishableKey) {
      throw new Error("Supabase haijasanidiwa. Angalia supabase-config.js.");
    }
    options = options || {};
    var headers = new Headers(options.headers || {});
    headers.set("apikey", config.publishableKey);
    if (options.session && options.session.access_token) {
      headers.set("Authorization", "Bearer " + options.session.access_token);
    }
    if (options.body && !(options.body instanceof Blob) && !headers.has("Content-Type")) {
      headers.set("Content-Type", "application/json");
    }
    var response = await fetch(config.url.replace(/\/$/, "") + path, {
      method: options.method || "GET",
      headers: headers,
      body: options.body
    });
    if (!response.ok) {
      var detail = await response.text();
      var message = "Supabase error (" + response.status + ")";
      try {
        var parsed = JSON.parse(detail);
        message = parsed.message || parsed.error_description || parsed.error || parsed.msg || message;
      } catch (error) {
        if (detail) message += ": " + detail.slice(0, 240);
      }
      throw new Error(message);
    }
    if (response.status === 204) return null;
    var type = response.headers.get("content-type") || "";
    return type.indexOf("application/json") !== -1 ? response.json() : response.text();
  }
  function mapItem(row) {
    return {
      id:row.id, title:row.title, category:row.category, status:row.status,
      date:row.item_date, location:row.location, description:row.description,
      reporter:row.reporter, contact:row.contact, image:row.image_url || "",
      recovered:row.recovered, createdAt:row.created_at
    };
  }
  async function getItems() {
    var rows = await request("/rest/v1/campus_items?select=*&order=created_at.desc");
    return rows.map(mapItem);
  }
  function itemCard(item) {
    var image = item.image ? '<img src="' + escapeHtml(item.image) + '" alt="' + escapeHtml(item.title) + '">' : '<span aria-hidden="true">' + iconFor(item.category) + "</span>";
    var status = item.recovered ? "returned" : item.status;
    return '<article class="item-card"><div class="item-image">' + image + '</div><div class="item-body"><div class="item-top"><h3>' + escapeHtml(item.title) + '</h3><span class="badge ' + status + '">' + statusLabel(status) + '</span></div><div class="item-meta"><span>◷ ' + formatDate(item.date) + '</span><span>⌖ ' + escapeHtml(item.location) + '</span></div><a class="details-link" href="details.html?id=' + encodeURIComponent(item.id) + '">Tazama maelezo <span>→</span></a></div></article>';
  }
  function showLoadError(target, error) {
    target.innerHTML = '<div class="empty-state"><strong>Imeshindikana kupakia taarifa</strong><p>' + escapeHtml(error.message) + '</p><button class="clear-button" type="button" data-retry>Jaribu tena</button></div>';
    target.querySelector("[data-retry]").addEventListener("click", function () { window.location.reload(); });
  }
  async function uploadImage(file) {
    if (!file || !file.size) return "";
    var allowed = ["image/jpeg", "image/png", "image/webp", "image/gif"];
    if (file.size > 4 * 1024 * 1024) throw new Error("Picha lazima iwe ndogo kuliko 4MB.");
    if (allowed.indexOf(file.type) === -1) throw new Error("Tumia picha ya JPG, PNG, WebP, au GIF.");
    var safeName = file.name.toLowerCase().replace(/[^a-z0-9._-]+/g, "-");
    var path = Date.now() + "-" + crypto.randomUUID() + "-" + safeName;
    await request("/storage/v1/object/item-images/" + encodeURIComponent(path), {
      method:"POST",
      headers:{"Content-Type":file.type, "x-upsert":"false"},
      body:file
    });
    return config.url.replace(/\/$/, "") + "/storage/v1/object/public/item-images/" + encodeURIComponent(path);
  }

  async function initHome() {
    var recentLost = document.getElementById("recentLostItems");
    var recentFound = document.getElementById("recentFoundItems");
    if (!recentLost && !recentFound) return;
    try {
      var items = await getItems();
      var totalEl = document.getElementById("totalItems");
      var returnedEl = document.getElementById("returnedItems");
      if (totalEl) totalEl.textContent = items.length;
      if (returnedEl) returnedEl.textContent = items.filter(function (item) { return item.recovered; }).length;
      if (recentLost) recentLost.innerHTML = items.filter(function (item) { return item.status === "lost" && !item.recovered; }).slice(0,3).map(itemCard).join("") || '<div class="empty-state">Hakuna ripoti ya kitu kilichopotea.</div>';
      if (recentFound) recentFound.innerHTML = items.filter(function (item) { return item.status === "found" && !item.recovered; }).slice(0,3).map(itemCard).join("") || '<div class="empty-state">Hakuna ripoti ya kitu kilichopatikana.</div>';
    } catch (error) {
      if (recentLost) showLoadError(recentLost, error);
      if (recentFound) recentFound.innerHTML = "";
    }
    var homeSearch = document.getElementById("homeSearch");
    if (homeSearch) homeSearch.addEventListener("submit", function (event) {
      event.preventDefault();
      var query = document.getElementById("homeSearchInput").value.trim();
      window.location.href = "items.html" + (query ? "?q=" + encodeURIComponent(query) : "");
    });
  }

  async function initBrowse() {
    var grid = document.getElementById("itemsGrid");
    if (!grid) return;
    var search = document.getElementById("searchInput");
    var category = document.getElementById("categoryFilter");
    var status = document.getElementById("statusFilter");
    var count = document.getElementById("resultCount");
    var params = new URLSearchParams(window.location.search);
    if (params.get("q")) search.value = params.get("q");
    if (params.get("status")) status.value = params.get("status");
    var items = [];
    async function load() {
      try { items = await getItems(); render(); }
      catch (error) { showLoadError(grid, error); }
    }
    function render() {
      var q = (search.value || "").toLowerCase();
      var cat = category.value;
      var stat = status.value;
      var visible = items.filter(function (item) {
        var text = (item.title + " " + item.location + " " + item.description).toLowerCase();
        var statusMatch = !stat || (stat === "returned" ? item.recovered : item.status === stat && !item.recovered);
        return (!q || text.indexOf(q) !== -1) && (!cat || item.category === cat) && statusMatch;
      });
      count.textContent = visible.length;
      grid.innerHTML = visible.length ? visible.map(itemCard).join("") : '<div class="empty-state"><strong>Hakuna matokeo</strong><p>Jaribu jina, eneo, au aina nyingine.</p></div>';
    }
    [search, category, status].forEach(function (control) {
      control.addEventListener(control === search ? "input" : "change", render);
    });
    document.getElementById("clearFilters").addEventListener("click", function () {
      search.value = ""; category.value = ""; status.value = ""; render();
    });
    await load();
  }

  function initReport() {
    var form = document.getElementById("reportForm");
    if (!form) return;
    var date = form.querySelector('[name="date"]');
    if (date) date.max = new Date().toISOString().slice(0,10);
    form.addEventListener("submit", async function (event) {
      event.preventDefault();
      var error = document.getElementById("formError");
      if (!form.checkValidity()) {
        error.textContent = "Tafadhali jaza sehemu zote zenye alama (*) kwa usahihi.";
        form.reportValidity();
        return;
      }
      var submit = form.querySelector('[type="submit"]');
      submit.disabled = true;
      error.textContent = "";
      try {
        var data = new FormData(form);
        var imageUrl = await uploadImage(data.get("image"));
        var result = await request("/rest/v1/campus_items", {
          method:"POST",
          headers:{"Prefer":"return=representation"},
          body:JSON.stringify({
            title:data.get("title").trim(),
            category:data.get("category"),
            status:data.get("status"),
            item_date:data.get("date"),
            location:data.get("location").trim(),
            description:data.get("description").trim(),
            reporter:data.get("reporter").trim(),
            contact:data.get("contact").trim(),
            image_url:imageUrl || null
          })
        });
        var item = mapItem(result[0]);
        form.reset();
        notify("Ripoti imehifadhiwa kwenye database.");
        window.setTimeout(function () { window.location.href = "details.html?id=" + encodeURIComponent(item.id); }, 450);
      } catch (submitError) {
        error.textContent = "Ripoti haijahifadhiwa: " + submitError.message;
      } finally {
        submit.disabled = false;
      }
    });
  }

  async function initDetails() {
    var target = document.getElementById("detailContent");
    if (!target) return;
    var id = new URLSearchParams(window.location.search).get("id");
    if (!id) {
      target.innerHTML = '<section class="page-header"><h1>Kitu hakijapatikana</h1><a class="button button-primary" href="items.html">Rudi kwa orodha</a></section>';
      return;
    }
    try {
      var rows = await request("/rest/v1/campus_items?select=*&id=eq." + encodeURIComponent(id) + "&limit=1");
      var item = rows.length ? mapItem(rows[0]) : null;
      if (!item) {
        target.innerHTML = '<section class="page-header"><h1>Kitu hakijapatikana</h1><a class="button button-primary" href="items.html">Rudi kwa orodha</a></section>';
        return;
      }
      var status = item.recovered ? "returned" : item.status;
      var image = item.image ? '<img src="' + escapeHtml(item.image) + '" alt="' + escapeHtml(item.title) + '">' : '<span aria-hidden="true">' + iconFor(item.category) + '</span>';
      var contactHref = /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(item.contact)
        ? "mailto:" + encodeURIComponent(item.contact)
        : "tel:" + encodeURIComponent(item.contact.replace(/[^\d+]/g, ""));
      target.innerHTML = '<section class="detail-layout"><div class="detail-image">' + image + '</div><div class="detail-copy"><span class="badge ' + status + '">' + statusLabel(status) + '</span><h1>' + escapeHtml(item.title) + '</h1><p>' + escapeHtml(item.description) + '</p><div class="detail-list"><div class="detail-row"><span>Aina</span><strong>' + escapeHtml(item.category) + '</strong></div><div class="detail-row"><span>Eneo</span><strong>' + escapeHtml(item.location) + '</strong></div><div class="detail-row"><span>Tarehe</span><strong>' + formatDate(item.date) + '</strong></div><div class="detail-row"><span>Ripoti na</span><strong>' + escapeHtml(item.reporter) + '</strong></div></div><a class="button button-primary" href="' + contactHref + '?subject=' + encodeURIComponent("Campus Lost & Found: " + item.title) + '">Wasiliana <span>→</span></a></section>';
    } catch (error) { showLoadError(target, error); }
  }

  function adminMessage(message, isError) {
    var el = document.getElementById("adminMessage");
    if (el) {
      el.textContent = message;
      el.className = isError ? "form-error" : "admin-success";
    }
  }
  async function adminSignIn(email, password) {
    var auth = await request("/auth/v1/token?grant_type=password", {
      method:"POST",
      body:JSON.stringify({email:email, password:password})
    });
    var session = {access_token:auth.access_token, refresh_token:auth.refresh_token, user:auth.user};
    var admins = await request("/rest/v1/admin_users?select=user_id&user_id=eq." + encodeURIComponent(auth.user.id), {session:session});
    if (!admins.length) {
      await request("/auth/v1/logout", {method:"POST", session:session});
      throw new Error("Akaunti hii haijaidhinishwa kuwa admin.");
    }
    saveSession(session);
    return session;
  }
  async function initAdmin() {
    var table = document.getElementById("adminRows");
    if (!table) return;
    var loginForm = document.getElementById("adminLogin");
    var panel = document.getElementById("adminPanel");
    var logout = document.getElementById("adminLogout");
    var session = getSession();
    function showLoggedIn(isLoggedIn) {
      loginForm.hidden = isLoggedIn;
      panel.hidden = !isLoggedIn;
      logout.hidden = !isLoggedIn;
    }
    async function render() {
      try {
        var items = await getItems();
        document.getElementById("adminTotal").textContent = items.length;
        document.getElementById("adminLost").textContent = items.filter(function (i) { return i.status === "lost" && !i.recovered; }).length;
        document.getElementById("adminFound").textContent = items.filter(function (i) { return i.status === "found" && !i.recovered; }).length;
        document.getElementById("adminRecovered").textContent = items.filter(function (i) { return i.recovered; }).length;
        table.innerHTML = items.map(function (item) {
          return '<tr><td><strong>' + escapeHtml(item.title) + '</strong><br><small>' + escapeHtml(item.id) + '</small></td><td><span class="badge ' + (item.recovered ? "returned" : item.status) + '">' + (item.recovered ? "Returned" : statusLabel(item.status)) + '</span></td><td>' + escapeHtml(item.location) + '</td><td>' + formatDate(item.date) + '</td><td><div class="table-actions"><button class="recover" type="button" data-action="recover" data-id="' + escapeHtml(item.id) + '">' + (item.recovered ? "Revert" : "Mark recovered") + '</button><button class="delete" type="button" data-action="delete" data-id="' + escapeHtml(item.id) + '">Delete</button></div></td></tr>';
        }).join("");
      } catch (error) {
        table.innerHTML = '<tr><td colspan="5">' + escapeHtml(error.message) + '</td></tr>';
      }
    }
    loginForm.addEventListener("submit", async function (event) {
      event.preventDefault();
      var button = loginForm.querySelector('[type="submit"]');
      button.disabled = true;
      try {
        session = await adminSignIn(loginForm.elements.email.value.trim(), loginForm.elements.password.value);
        showLoggedIn(true);
        loginForm.reset();
        adminMessage("Umeingia kama admin.");
        await render();
      } catch (error) {
        adminMessage("Imeshindikana kuingia: " + error.message, true);
      } finally { button.disabled = false; }
    });
    logout.addEventListener("click", async function () {
      try { if (session) await request("/auth/v1/logout", {method:"POST", session:session}); }
      finally {
        saveSession(null);
        session = null;
        showLoggedIn(false);
        adminMessage("Umetoka kwenye akaunti.");
      }
    });
    table.addEventListener("click", async function (event) {
      var button = event.target.closest("button[data-action]");
      if (!button || !session) return;
      button.disabled = true;
      try {
        var id = encodeURIComponent(button.dataset.id);
        if (button.dataset.action === "delete") {
          var row = button.closest("tr");
          var name = row.querySelector("strong").textContent;
          if (!window.confirm('Futa ripoti ya "' + name + '"?')) return;
          await request("/rest/v1/campus_items?id=eq." + id, {method:"DELETE", session:session});
          notify("Ripoti imefutwa.");
        } else {
          var current = button.textContent.trim() === "Revert";
          await request("/rest/v1/campus_items?id=eq." + id, {
            method:"PATCH", session:session,
            headers:{"Prefer":"return=minimal"},
            body:JSON.stringify({recovered:!current})
          });
          notify(current ? "Hali imerejeshwa." : "Kitu kimewekwa kuwa kimerudishwa.");
        }
        await render();
      } catch (error) {
        adminMessage("Kitendo kimeshindikana: " + error.message, true);
      } finally { button.disabled = false; }
    });
    logout.hidden = !session;
    showLoggedIn(Boolean(session));
    if (session) await render();
  }

  function start() {
    menuSetup();
    initHome();
    initBrowse();
    initReport();
    initDetails();
    initAdmin();
  }
  start();
})();

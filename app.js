(function () {
  "use strict";

  var STORAGE_KEY = "campusLostFoundItems";
  var sampleItems = [
    {id:"LF-1001", title:"MacBook Pro 13-inch", category:"Elektroniki", status:"lost", date:"2026-12-28", location:"Chuo cha Computer Science", description:"Laptop yenye sticker ya blue na nyeusi kwenye cover. Inayo makaratasi ya shule.", reporter:"Amina M.", contact:"amina@example.com", image:"", recovered:false, createdAt:"2026-12-28T09:20:00"},
    {id:"LF-1002", title:"Aina ya kadi ya usajili", category:"Vifaa vya kibinafsi", status:"found", date:"2026-12-27", location:"Maktaba - Level 2", description:"Kadi ya mwanafunzi yenye jina lenye herufi M, limepatikana kwenye meza ya kusomea.", reporter:"Juma K.", contact:"0712 000 000", image:"", recovered:false, createdAt:"2026-12-27T14:10:00"},
    {id:"LF-1003", title:"Simu ya Samsung Galaxy", category:"Elektroniki", status:"found", date:"2026-12-26", location:"Dining Hall", description:"Simu nyeusi ya Samsung ndani ya kipochi cha kijani.", reporter:"Neema S.", contact:"neema@example.com", image:"", recovered:true, createdAt:"2026-12-26T12:30:00"},
    {id:"LF-1004", title:"Mkoba mwekundu", category:"Mavazi", status:"lost", date:"2026-12-25", location:"Uwanja wa michezo", description:"Mkoba mdogo mwekundu wenye zipper ya dhahabu na chaneli moja.", reporter:"David P.", contact:"0788 000 000", image:"", recovered:false, createdAt:"2026-12-25T17:45:00"},
    {id:"LF-1005", title:"Vitabu vya Web Technologies", category:"Vitabu", status:"found", date:"2026-12-24", location:"Lecture Room 12", description:"Seti ya vitabu viwili vya Web Technologies na mada iliyowekwa kwa kalamu.", reporter:"Fatma A.", contact:"fatma@example.com", image:"", recovered:false, createdAt:"2026-12-24T11:15:00"},
    {id:"LF-1006", title:"Mfunguo wa chumba", category:"Vingine", status:"lost", date:"2026-12-23", location:"Hostel B - Barabara", description:"Fungu la funguo 3 lililo na keychain ya buluu.", reporter:"John M.", contact:"0799 000 000", image:"", recovered:true, createdAt:"2026-12-23T08:40:00"}
  ];

  function getItems() {
    var stored = localStorage.getItem(STORAGE_KEY);
    if (!stored) {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(sampleItems));
      return sampleItems.slice();
    }
    try { return JSON.parse(stored); } catch (error) { return sampleItems.slice(); }
  }
  function saveItems(items) { localStorage.setItem(STORAGE_KEY, JSON.stringify(items)); }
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
    var parts = date.split("-");
    if (parts.length !== 3) return date;
    return parts[2] + "/" + parts[1] + "/" + parts[0];
  }
  function statusLabel(status) {
    return status === "lost" ? "Lost" : status === "found" ? "Found" : "Returned";
  }
  function menuSetup() {
    var button = document.querySelector(".menu-button");
    var nav = document.querySelector(".nav-links");
    if (button && nav) button.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      button.setAttribute("aria-expanded", String(open));
    });
  }
  function itemCard(item) {
    var image = item.image ? '<img src="' + item.image + '" alt="' + escapeHtml(item.title) + '">' : '<span aria-hidden="true">' + iconFor(item.category) + "</span>";
    var status = item.recovered ? "returned" : item.status;
    return '<article class="item-card"><div class="item-image">' + image + '</div><div class="item-body"><div class="item-top"><h3>' + escapeHtml(item.title) + '</h3><span class="badge ' + status + '">' + statusLabel(status) + '</span></div><div class="item-meta"><span>◷ ' + formatDate(item.date) + '</span><span>⌖ ' + escapeHtml(item.location) + '</span></div><a class="details-link" href="details.html?id=' + encodeURIComponent(item.id) + '">Tazama maelezo <span>→</span></a></div></article>';
  }
  function toast(message) {
    var box = document.querySelector(".toast");
    if (!box) { box = document.createElement("div"); box.className = "toast"; box.setAttribute("role","status"); document.body.appendChild(box); }
    box.textContent = message;
    box.classList.add("show");
    window.setTimeout(function () { box.classList.remove("show"); }, 3500);
  }

  function initHome() {
    var items = getItems();
    var returned = items.filter(function (item) { return item.recovered; }).length;
    var totalEl = document.getElementById("totalItems");
    var returnedEl = document.getElementById("returnedItems");
    if (totalEl) totalEl.textContent = items.length;
    if (returnedEl) returnedEl.textContent = returned;
    var recentByAge = items.slice().sort(function (a,b) { return (b.createdAt || "").localeCompare(a.createdAt || ""); });
    var recentLost = document.getElementById("recentLostItems");
    var recentFound = document.getElementById("recentFoundItems");
    if (recentLost) recentLost.innerHTML = recentByAge.filter(function (item) { return item.status === "lost" && !item.recovered; }).slice(0,3).map(itemCard).join("") || '<div class="empty-state">Hakuna ripoti ya kitu kilichopotea.</div>';
    if (recentFound) recentFound.innerHTML = recentByAge.filter(function (item) { return item.status === "found" && !item.recovered; }).slice(0,3).map(itemCard).join("") || '<div class="empty-state">Hakuna ripoti ya kitu kilichopatikana.</div>';
    var homeSearch = document.getElementById("homeSearch");
    if (homeSearch) homeSearch.addEventListener("submit", function (event) {
      event.preventDefault();
      var query = document.getElementById("homeSearchInput").value.trim();
      window.location.href = "items.html" + (query ? "?q=" + encodeURIComponent(query) : "");
    });
  }

  function initBrowse() {
    var grid = document.getElementById("itemsGrid");
    if (!grid) return;
    var search = document.getElementById("searchInput");
    var category = document.getElementById("categoryFilter");
    var status = document.getElementById("statusFilter");
    var count = document.getElementById("resultCount");
    var params = new URLSearchParams(window.location.search);
    if (params.get("q") && search) search.value = params.get("q");
    if (params.get("status") && status) status.value = params.get("status");
    function filter() {
      var q = (search.value || "").toLowerCase();
      var cat = category.value;
      var stat = status.value;
      var items = getItems().filter(function (item) {
        var text = (item.title + " " + item.location + " " + item.description).toLowerCase();
        var statusMatch = !stat || (stat === "returned" ? item.recovered : item.status === stat && !item.recovered);
        return (!q || text.indexOf(q) !== -1) && (!cat || item.category === cat) && statusMatch;
      });
      count.textContent = items.length;
      grid.innerHTML = items.length ? items.map(itemCard).join("") : '<div class="empty-state"><strong>Hakuna matokeo</strong><p>Jaribu jina, eneo, au aina nyingine.</p></div>';
    }
    [search, category, status].forEach(function (control) { control.addEventListener(control === search ? "input" : "change", filter); });
    document.getElementById("clearFilters").addEventListener("click", function () { search.value = ""; category.value = ""; status.value = ""; filter(); });
    filter();
  }

  function initReport() {
    var form = document.getElementById("reportForm");
    if (!form) return;
    var date = form.querySelector('[name="date"]');
    if (date) date.max = new Date().toISOString().slice(0,10);
    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var error = document.getElementById("formError");
      if (!form.checkValidity()) { error.textContent = "Tafadhali jaza sehemu zote zenye alama (*) kwa usahihi."; form.reportValidity(); return; }
      var data = new FormData(form);
      var file = data.get("image");
      var finish = function (imageData) {
        var items = getItems();
        var status = data.get("status");
        var record = {
          id:"LF-" + Date.now().toString().slice(-6),
          title:data.get("title").trim(),
          category:data.get("category"),
          status:status,
          date:data.get("date"),
          location:data.get("location").trim(),
          description:data.get("description").trim(),
          reporter:data.get("reporter").trim(),
          contact:data.get("contact").trim(),
          image:imageData,
          recovered:false,
          createdAt:new Date().toISOString()
        };
        items.unshift(record);
        saveItems(items);
        form.reset();
        error.textContent = "";
        toast("Ripoti imetumwa kikamilifu.");
        window.setTimeout(function () { window.location.href = "details.html?id=" + encodeURIComponent(record.id); }, 700);
      };
      if (file && file.size) {
        if (file.size > 4 * 1024 * 1024) { error.textContent = "Picha lazima iwe na ukubwa chini ya 4MB."; return; }
        var reader = new FileReader();
        reader.onload = function () { finish(reader.result); };
        reader.readAsDataURL(file);
      } else finish("");
    });
  }

  function initDetails() {
    var target = document.getElementById("detailContent");
    if (!target) return;
    var id = new URLSearchParams(window.location.search).get("id");
    var item = getItems().find(function (entry) { return entry.id === id; });
    if (!item) { target.innerHTML = '<section class="page-header"><h1>Kitu hakijapatikana</h1><a class="button button-primary" href="items.html">Rudi kwa orodha</a></section>'; return; }
    var status = item.recovered ? "returned" : item.status;
    var image = item.image ? '<img src="' + item.image + '" alt="' + escapeHtml(item.title) + '">' : '<span aria-hidden="true">' + iconFor(item.category) + '</span>';
    target.innerHTML = '<section class="detail-layout"><div class="detail-image">' + image + '</div><div class="detail-copy"><span class="badge ' + status + '">' + statusLabel(status) + '</span><h1>' + escapeHtml(item.title) + '</h1><p>' + escapeHtml(item.description) + '</p><div class="detail-list"><div class="detail-row"><span>Aina</span><strong>' + escapeHtml(item.category) + '</strong></div><div class="detail-row"><span>Eneo</span><strong>' + escapeHtml(item.location) + '</strong></div><div class="detail-row"><span>Tarehe</span><strong>' + formatDate(item.date) + '</strong></div><div class="detail-row"><span>Ripoti na</span><strong>' + escapeHtml(item.reporter) + '</strong></div></div><a class="button button-primary" href="mailto:' + encodeURIComponent(item.contact) + '?subject=' + encodeURIComponent("Campus Lost & Found: " + item.title) + '">Wasiliana <span>→</span></a></section>';
  }

  function initAdmin() {
    var table = document.getElementById("adminRows");
    if (!table) return;
    function render() {
      var items = getItems();
      document.getElementById("adminTotal").textContent = items.length;
      document.getElementById("adminLost").textContent = items.filter(function (i) { return i.status === "lost" && !i.recovered; }).length;
      document.getElementById("adminFound").textContent = items.filter(function (i) { return i.status === "found" && !i.recovered; }).length;
      document.getElementById("adminRecovered").textContent = items.filter(function (i) { return i.recovered; }).length;
      table.innerHTML = items.map(function (item) {
        return '<tr><td><strong>' + escapeHtml(item.title) + '</strong><br><small>' + escapeHtml(item.id) + '</small></td><td><span class="badge ' + (item.recovered ? "returned" : item.status) + '">' + (item.recovered ? "Returned" : statusLabel(item.status)) + '</span></td><td>' + escapeHtml(item.location) + '</td><td>' + formatDate(item.date) + '</td><td><div class="table-actions"><button class="recover" type="button" data-action="recover" data-id="' + escapeHtml(item.id) + '">' + (item.recovered ? "Revert" : "Mark recovered") + '</button><button class="delete" type="button" data-action="delete" data-id="' + escapeHtml(item.id) + '">Delete</button></div></td></tr>';
      }).join("");
    }
    table.addEventListener("click", function (event) {
      var button = event.target.closest("button[data-action]");
      if (!button) return;
      var items = getItems();
      var item = items.find(function (entry) { return entry.id === button.dataset.id; });
      if (!item) return;
      if (button.dataset.action === "delete") {
        if (!window.confirm("Je, unataka kufuta ripoti ya \"" + item.title + "\"?")) return;
        saveItems(items.filter(function (entry) { return entry.id !== item.id; }));
        toast("Ripoti imefutwa.");
      } else {
        item.recovered = !item.recovered;
        saveItems(items);
        toast(item.recovered ? "Kitu kimewekwa kuwa kimerudishwa." : "Hali ya kitu imerejeshwa.");
      }
      render();
    });
    document.getElementById("resetData").addEventListener("click", function () {
      if (window.confirm("Rejesha taarifa za mfano?")) { saveItems(sampleItems); render(); toast("Taarifa za mfano zimerudishwa."); }
    });
    render();
  }

  menuSetup();
  initHome();
  initBrowse();
  initReport();
  initDetails();
  initAdmin();
})();

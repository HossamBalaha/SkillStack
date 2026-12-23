// SkillStack site application logic — shared across pages.
// The skill browser (skills.html) is the heavy part: a client-side search
// engine over the generated skills.json index with filters, deep-linkable
// URL state, and keyboard support. Everything works under the /skillstack/
// subpath because every asset URL is relative.

(function () {
  "use strict";

  // ── Shared state ─────────────────────────────────────────────────────
  var siteData = null;
  var skills = [];
  var state = { q: "", theme: "", diff: "", tag: "", sort: "relevance", showAll: false };
  var dataLoaded = false;
  var renderTimer = null;
  var renderCap = 60;

  // ── Utilities ────────────────────────────────────────────────────────

  // Escape text for safe HTML interpolation.
  function escapeHtml(value) {
    return String(value).replace(/[&<>"']/g, function (ch) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[ch];
    });
  }

  // Debounce a callback by the given milliseconds.
  function debounce(fn, wait) {
    var timer = null;
    return function () {
      var args = arguments;
      var self = this;
      clearTimeout(timer);
      timer = setTimeout(function () { fn.apply(self, args); }, wait);
    };
  }

  // Tokenize a string into lowercase alphanumeric words.
  function tokenize(text) {
    return String(text || "").toLowerCase().split(/[^a-z0-9]+/).filter(function (t) { return t.length > 0; });
  }

  // Conservative plural stripping so "tells" matches "tell".
  function stem(token) {
    if (token.length > 4 && token.slice(-3) === "ies") { return token.slice(0, -3) + "y"; }
    if (token.length > 3 && token.slice(-1) === "s" && token.slice(-2) !== "ss") { return token.slice(0, -1); }
    return token;
  }

  // ── Theme (light/dark) toggle ────────────────────────────────────────

  function initThemeToggle() {
    var button = document.getElementById("themeToggle");
    if (!button) { return; }
    var update = function () {
      var theme = document.documentElement.getAttribute("data-theme") === "dark" ? "dark" : "light";
      button.setAttribute("aria-label", theme === "dark" ? "Switch to the light theme" : "Switch to the dark theme");
      button.textContent = theme === "dark" ? "☀" : "☾";
    };
    button.addEventListener("click", function () {
      var current = document.documentElement.getAttribute("data-theme") === "dark" ? "dark" : "light";
      var next = current === "dark" ? "light" : "dark";
      document.documentElement.setAttribute("data-theme", next);
      try { localStorage.setItem("skillstack-theme", next); } catch (err) {}
      update();
    });
    update();
  }

  // ── Footer version stamp ─────────────────────────────────────────────

  function stampVersion() {
    var targets = document.querySelectorAll("[data-version-stamp]");
    targets.forEach(function (el) {
      if (siteData) { el.textContent = "v" + siteData.Version + " · " + siteData.DateReleased; }
    });
    var counts = document.querySelectorAll("[data-skill-count]");
    counts.forEach(function (el) {
      if (siteData) { el.textContent = String(siteData.TotalSkills); }
    });
    var themeCounts = document.querySelectorAll("[data-theme-count]");
    themeCounts.forEach(function (el) {
      if (siteData) { el.textContent = String(siteData.TotalThemes); }
    });
  }

  // ── Data loading ─────────────────────────────────────────────────────

  function loadData(callback) {
    if (dataLoaded) { callback(); return; }
    fetch("assets/site.json").then(function (r) { return r.json(); }).then(function (site) {
      siteData = site;
      return fetch("assets/skills.json").then(function (r) { return r.json(); });
    }).then(function (list) {
      skills = list.map(function (s) {
        var nameTokens = tokenize(s.Name).map(stem);
        var tagTokens = s.Tags.map(function (t) { return tokenize(t).map(stem); }).reduce(function (a, b) { return a.concat(b); }, []);
        var descTokens = tokenize(s.Description).map(stem);
        var haystack = " " + (s.Name + " " + s.Tags.join(" ") + " " + s.Description).toLowerCase() + " ";
        return Object.assign({}, s, {
          NameTokens: nameTokens,
          TagTokens: tagTokens,
          DescTokens: descTokens,
          Haystack: haystack
        });
      });
      dataLoaded = true;
      stampVersion();
      callback();
    }).catch(function (err) {
      console.error("Failed to load the site data:", err);
      var list = document.getElementById("skillList");
      if (list) {
        list.innerHTML = '<p class="card">Failed to load the skill index. Please refresh the page, or browse the <a href="https://github.com/HossamBalaha/skillstack">repository index</a> instead.</p>';
      }
    });
  }

  // ── Search scoring ───────────────────────────────────────────────────

  // Score one skill against the query tokens.
  function scoreSkill(skill, queryTokens, rawQuery) {
    var score = 0;
    queryTokens.forEach(function (token) {
      var stemmed = stem(token);
      if (skill.NameTokens.indexOf(stemmed) !== -1) { score += 10; }
      else if (skill.TagTokens.indexOf(stemmed) !== -1) { score += 4; }
      else if (skill.DescTokens.indexOf(stemmed) !== -1) { score += 1; }
      else if (token.length >= 3 && skill.Haystack.indexOf(token) !== -1) { score += 1; }
    });
    // A raw substring hit on the full skill name is the strongest signal.
    if (rawQuery && skill.Name.toLowerCase().indexOf(rawQuery) !== -1) { score += 12; }
    return score;
  }

  // ── URL state (hash) ─────────────────────────────────────────────────

  function readStateFromHash() {
    var hash = decodeURIComponent(window.location.hash.replace(/^#/, ""));
    var params = {};
    hash.split("&").forEach(function (pair) {
      var kv = pair.split("=");
      if (kv[0]) { params[kv[0]] = kv.slice(1).join("=") || ""; }
    });
    state.q = params.q || "";
    state.theme = params.theme || "";
    state.diff = params.diff || "";
    state.tag = params.tag || "";
    state.sort = params.sort || "relevance";
    state.showAll = false;
  }

  function writeStateToHash() {
    var parts = [];
    if (state.q) { parts.push("q=" + encodeURIComponent(state.q)); }
    if (state.theme) { parts.push("theme=" + encodeURIComponent(state.theme)); }
    if (state.diff) { parts.push("diff=" + encodeURIComponent(state.diff)); }
    if (state.tag) { parts.push("tag=" + encodeURIComponent(state.tag)); }
    if (state.sort && state.sort !== "relevance") { parts.push("sort=" + encodeURIComponent(state.sort)); }
    var next = parts.length ? "#" + parts.join("&") : "#";
    if (next !== window.location.hash) {
      history.replaceState(null, "", next === "#" ? window.location.pathname + window.location.search : next);
    }
  }

  // ── Highlighting ─────────────────────────────────────────────────────

  // Wrap the first match of each query token with <mark>.
  function highlight(text, queryTokens) {
    var escaped = escapeHtml(text);
    queryTokens.forEach(function (token) {
      if (token.length < 2) { return; }
      var pattern = new RegExp("(" + token.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "i");
      escaped = escaped.replace(pattern, "<mark>$1</mark>");
    });
    return escaped;
  }

  // ── Rendering ────────────────────────────────────────────────────────

  function difficultyBadge(difficulty) {
    var cls = difficulty === "beginner" ? " beginner" : difficulty === "advanced" ? " advanced" : "";
    return '<span class="badge badge-difficulty' + cls + '">' + escapeHtml(difficulty || "—") + "</span>";
  }

  function permissionIcons(perms) {
    var icons = [];
    icons.push('<span class="perm" title="Reads files">📄</span>');
    if (perms && perms.write_files) { icons.push('<span class="perm" title="Writes files">✍️</span>'); }
    if (perms && perms.network) { icons.push('<span class="perm" title="Uses the network">🌐</span>'); }
    if (perms && perms.execute_code) { icons.push('<span class="perm" title="Executes code">⚡</span>'); }
    return icons.join("");
  }

  function renderSkillCard(skill, queryTokens) {
    var tags = skill.Tags.slice(0, 6).map(function (tag) {
      return '<button type="button" class="tag-chip" data-tag="' + escapeHtml(tag) + '" aria-label="Filter by tag ' + escapeHtml(tag) + '">' + escapeHtml(tag) + "</button>";
    }).join("");
    var related = skill.Related.slice(0, 3).map(function (rel) {
      var relName = rel.split("/").pop();
      return '<button type="button" class="mini-btn" data-related="' + escapeHtml(rel) + '" aria-label="Show the related skill ' + escapeHtml(relName) + '">↗ ' + escapeHtml(relName) + "</button>";
    }).join("");
    var badges = '<span class="badge badge-theme">' + escapeHtml(skill.Theme) + "</span>" + difficultyBadge(skill.Difficulty);
    if (skill.HasLite) { badges += '<span class="badge badge-lite" title="Ships a condensed LITE.md variant">LITE</span>'; }
    if (skill.HasTranslations) { badges += '<span class="badge badge-lite" title="Ships Arabic and/or Chinese translations">AR·ZH</span>'; }
    return (
      '<article class="skill-card" data-path="' + escapeHtml(skill.Path) + '">' +
        '<div class="top">' +
          '<a class="name" href="' + escapeHtml(skill.Url) + '" target="_blank" rel="noopener">' + highlight(skill.Name, queryTokens) + "</a>" +
          '<span class="badges">' + badges + "</span>" +
        "</div>" +
        '<p class="desc">' + highlight(skill.Description, queryTokens) + "</p>" +
        '<div class="meta">' +
          '<span title="Estimated tokens when loaded">≈ ' + skill.Tokens + " tokens</span>" +
          permissionIcons(skill.Permissions) +
        "</div>" +
        '<div class="tags">' + tags + "</div>" +
        '<div class="foot">' +
          '<button type="button" class="mini-btn copy-path" data-copy="' + escapeHtml(skill.Path) + '">Copy path</button>' +
          '<a class="mini-btn" href="' + escapeHtml(skill.Url) + '" target="_blank" rel="noopener">View SKILL.md ↗</a>' +
          related +
        "</div>" +
      "</article>"
    );
  }

  function renderSkeletons(count) {
    var html = "";
    for (var i = 0; i < count; i += 1) {
      html += '<div class="skeleton-card" role="presentation"><div class="skeleton-row w35"></div><div class="skeleton-row"></div><div class="skeleton-row w80"></div><div class="skeleton-row w60"></div></div>';
    }
    return html;
  }

  function applyFiltersAndSort() {
    var queryTokens = tokenize(state.q);
    var rawQuery = state.q.trim().toLowerCase();
    var pool = skills.filter(function (s) {
      if (state.theme && s.Theme !== state.theme) { return false; }
      if (state.diff && (s.Difficulty || "") !== state.diff) { return false; }
      if (state.tag && s.Tags.indexOf(state.tag) === -1) { return false; }
      return true;
    });
    var scored;
    if (rawQuery) {
      scored = pool.map(function (s) { return { skill: s, score: scoreSkill(s, queryTokens, rawQuery) }; });
      scored = scored.filter(function (entry) { return entry.score > 0; });
    } else {
      scored = pool.map(function (s) { return { skill: s, score: 0 }; });
    }
    var sort = rawQuery && state.sort === "relevance" ? "relevance" : (rawQuery ? state.sort : (state.sort === "relevance" ? "name" : state.sort));
    scored.sort(function (a, b) {
      if (sort === "relevance") {
        if (b.score !== a.score) { return b.score - a.score; }
        return a.skill.Name.localeCompare(b.skill.Name);
      }
      if (sort === "tokens") { return a.skill.Tokens - b.skill.Tokens || a.skill.Name.localeCompare(b.skill.Name); }
      if (sort === "theme") { return a.skill.Theme.localeCompare(b.skill.Theme) || a.skill.Name.localeCompare(b.skill.Name); }
      if (sort === "difficulty") {
        var order = { beginner: 0, intermediate: 1, advanced: 2 };
        return (order[a.skill.Difficulty] ?? 3) - (order[b.skill.Difficulty] ?? 3) || a.skill.Name.localeCompare(b.skill.Name);
      }
      return a.skill.Name.localeCompare(b.skill.Name);
    });
    return { list: scored, queryTokens: queryTokens, rawQuery: rawQuery };
  }

  function render() {
    var list = document.getElementById("skillList");
    var meta = document.getElementById("resultMeta");
    if (!list || !dataLoaded) { return; }
    var result = applyFiltersAndSort();
    var total = result.list.length;
    var shown = state.showAll ? total : Math.min(total, renderCap);
    var queryTokens = result.queryTokens;
    var header;
    if (total === 0) {
      header = "No skills match" + (result.rawQuery ? ' "' + escapeHtml(state.q) + '"' : " the current filters") + ".";
      list.innerHTML =
        '<div class="card" style="grid-column:1/-1">' +
          "<p><strong>" + header + "</strong></p>" +
          '<p class="goal">Try one of these:</p>' +
          '<div class="filter-row">' +
            '<button type="button" class="chip" id="clearAll">✕ Clear search and filters</button>' +
            '<button type="button" class="chip" data-quick="latex">latex</button>' +
            '<button type="button" class="chip" data-quick="citation">citation</button>' +
            '<button type="button" class="chip" data-quick="pytorch">pytorch</button>' +
            '<button type="button" class="chip" data-quick="hallucination">hallucination</button>' +
            '<button type="button" class="chip" data-quick="docker">docker</button>' +
          "</div>" +
        "</div>";
    } else {
      header = (result.rawQuery ? "Matches for " : "Showing ") + "<strong>" + total + "</strong> skill" + (total === 1 ? "" : "s") + (result.rawQuery ? ' for "' + escapeHtml(state.q) + '"' : "") + (state.theme ? " in " + escapeHtml(state.theme) : "") + (state.tag ? " tagged " + escapeHtml(state.tag) : "") + ".";
      var cards = result.list.slice(0, shown).map(function (entry) { return renderSkillCard(entry.skill, queryTokens); }).join("");
      if (!state.showAll && total > shown) {
        cards += '<div class="card" style="grid-column:1/-1;text-align:center"><button type="button" class="btn btn-ghost" id="showAll">Show all ' + total + " skills</button></div>";
      }
      list.innerHTML = cards;
    }
    meta.innerHTML = header;
    // Wire the dynamic buttons.
    var clearAll = document.getElementById("clearAll");
    if (clearAll) { clearAll.addEventListener("click", function () { clearEverything(); }); }
    var showAll = document.getElementById("showAll");
    if (showAll) {
      showAll.addEventListener("click", function () {
        state.showAll = true;
        render();
      });
    }
    list.querySelectorAll("[data-quick]").forEach(function (chip) {
      chip.addEventListener("click", function () {
        state.q = chip.getAttribute("data-quick");
        syncControls();
        writeStateToHash();
        render();
      });
    });
    list.querySelectorAll("[data-tag]").forEach(function (chip) {
      chip.addEventListener("click", function () {
        state.tag = chip.getAttribute("data-tag");
        syncControls();
        writeStateToHash();
        render();
      });
    });
    list.querySelectorAll("[data-related]").forEach(function (chip) {
      chip.addEventListener("click", function () {
        var rel = chip.getAttribute("data-related");
        state.q = rel.split("/").pop();
        state.theme = "";
        syncControls();
        writeStateToHash();
        render();
        document.getElementById("searchInput").focus();
      });
    });
    list.querySelectorAll(".copy-path").forEach(function (button) {
      button.addEventListener("click", function () {
        var path = button.getAttribute("data-copy");
        var done = function () {
          button.textContent = "Copied ✓";
          button.classList.add("copied");
          setTimeout(function () { button.textContent = "Copy path"; button.classList.remove("copied"); }, 1600);
        };
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(path).then(done, done);
        } else {
          var area = document.createElement("textarea");
          area.value = path;
          document.body.appendChild(area);
          area.select();
          try { document.execCommand("copy"); } catch (err) {}
          document.body.removeChild(area);
          done();
        }
      });
    });
  }

  function clearEverything() {
    state.q = "";
    state.theme = "";
    state.diff = "";
    state.tag = "";
    state.showAll = false;
    syncControls();
    writeStateToHash();
    render();
  }

  // ── Controls ─────────────────────────────────────────────────────────

  function syncControls() {
    var input = document.getElementById("searchInput");
    if (input && input.value !== state.q) { input.value = state.q; }
    document.querySelectorAll("#themeChips .chip").forEach(function (chip) {
      chip.setAttribute("aria-pressed", chip.getAttribute("data-theme") === state.theme ? "true" : "false");
    });
    var diffSelect = document.getElementById("diffSelect");
    if (diffSelect) { diffSelect.value = state.diff; }
    var sortSelect = document.getElementById("sortSelect");
    if (sortSelect) { sortSelect.value = state.sort; }
    var tagButton = document.getElementById("activeTag");
    if (tagButton) {
      if (state.tag) {
        tagButton.style.display = "";
        tagButton.textContent = "tag: " + state.tag + " ✕";
      } else {
        tagButton.style.display = "none";
      }
    }
  }

  function buildThemeChips() {
    var holder = document.getElementById("themeChips");
    if (!holder || !siteData) { return; }
    var html = '<button type="button" class="chip" data-theme="" aria-pressed="true">All <span class="n">' + siteData.TotalSkills + "</span></button>";
    siteData.Themes.forEach(function (theme) {
      html += '<button type="button" class="chip" data-theme="' + escapeHtml(theme.Name) + '" aria-pressed="false">' + escapeHtml(theme.Name) + ' <span class="n">' + theme.SkillCount + "</span></button>";
    });
    holder.innerHTML = html;
    holder.querySelectorAll(".chip").forEach(function (chip) {
      chip.addEventListener("click", function () {
        state.theme = chip.getAttribute("data-theme");
        state.showAll = false;
        syncControls();
        writeStateToHash();
        render();
      });
    });
  }

  function initControls() {
    var input = document.getElementById("searchInput");
    if (input) {
      var debouncedInput = debounce(function () {
        state.q = input.value;
        state.showAll = false;
        writeStateToHash();
        render();
      }, 150);
      input.addEventListener("input", debouncedInput);
      // "/" anywhere focuses the search box; Escape clears or blurs it.
      document.addEventListener("keydown", function (event) {
        if (event.key === "/" && document.activeElement !== input && !event.ctrlKey && !event.metaKey && !event.altKey) {
          event.preventDefault();
          input.focus();
          input.select();
        }
        if (event.key === "Escape" && document.activeElement === input) {
          if (input.value) {
            input.value = "";
            state.q = "";
            state.showAll = false;
            writeStateToHash();
            render();
          } else {
            input.blur();
          }
        }
      });
    }
    var diffSelect = document.getElementById("diffSelect");
    if (diffSelect) {
      diffSelect.addEventListener("change", function () {
        state.diff = diffSelect.value;
        state.showAll = false;
        writeStateToHash();
        render();
      });
    }
    var sortSelect = document.getElementById("sortSelect");
    if (sortSelect) {
      sortSelect.addEventListener("change", function () {
        state.sort = sortSelect.value;
        writeStateToHash();
        render();
      });
    }
    var tagButton = document.getElementById("activeTag");
    if (tagButton) {
      tagButton.addEventListener("click", function () {
        state.tag = "";
        syncControls();
        writeStateToHash();
        render();
      });
    }
    var clearButton = document.getElementById("clearFilters");
    if (clearButton) { clearButton.addEventListener("click", clearEverything); }
    // Follow back/forward navigation through the hash.
    window.addEventListener("hashchange", function () {
      readStateFromHash();
      syncControls();
      render();
    });
  }

  // ── Landing page theme grid ──────────────────────────────────────────

  function buildThemeGrid() {
    var grid = document.getElementById("themeGrid");
    if (!grid || !siteData) { return; }
    var icons = {
      "academic-research": "🎓", "style-integrity": "🛡", "ml-engineering": "⚙️", "data-engineering": "🔬",
      visualization: "📊", "writing-citation": "📝", "ai-text": "🤖", "ai-output-judgement": "🔍",
      "project-tooling": "🧰", "prompt-engineering": "🧩", "ethics-compliance": "⚖️", devops: "☸️",
      "teaching-pedagogy": "🍎", "data-storytelling": "🎬"
    };
    var html = "";
    siteData.Themes.forEach(function (theme) {
      html += '<a class="theme-card" href="skills.html#theme=' + encodeURIComponent(theme.Name) + '">' +
        '<div class="name"><span class="fi">' + (icons[theme.Name] || "•") + "</span>" + escapeHtml(theme.Name) + '<span class="n">' + theme.SkillCount + "</span></div>" +
        '<div class="desc">' + escapeHtml(theme.Summary) + "</div></a>";
    });
    grid.innerHTML = html;
  }

  // ── Service worker (http/https only) ─────────────────────────────────

  function showUpdateBanner() {
    if (document.getElementById("swUpdate")) { return; }
    var bar = document.createElement("div");
    bar.id = "swUpdate";
    bar.className = "sw-update";
    bar.setAttribute("role", "status");
    bar.innerHTML =
      '<span>A new version of the site is available.</span>' +
      '<button type="button" id="swUpdateReload">Reload</button>' +
      '<button type="button" id="swUpdateDismiss">Dismiss</button>';
    document.body.appendChild(bar);
    document.getElementById("swUpdateReload").addEventListener("click", function () { location.reload(); });
    document.getElementById("swUpdateDismiss").addEventListener("click", function () { bar.remove(); });
  }

  function registerServiceWorker() {
    if (window.location.protocol === "http:" || window.location.protocol === "https:") {
      if ("serviceWorker" in navigator) {
        window.addEventListener("load", function () {
          navigator.serviceWorker.register("sw.js").then(function (registration) {
            registration.addEventListener("updatefound", function () {
              var installing = registration.installing;
              if (!installing) { return; }
              installing.addEventListener("statechange", function () {
                if (installing.state === "installed" && navigator.serviceWorker.controller) {
                  // A new release finished installing in the background; offer the reload
                  // so a long-lived tab never keeps serving the previous release silently.
                  showUpdateBanner();
                }
              });
            });
          }).catch(function () {
            // Registration failure is non-fatal: the site works without offline support.
          });
        });
      }
    }
  }

  // ── Boot ─────────────────────────────────────────────────────────────

  document.addEventListener("DOMContentLoaded", function () {
    initThemeToggle();
    var isBrowser = Boolean(document.getElementById("skillList"));
    var isLanding = Boolean(document.getElementById("themeGrid"));
    if (!isBrowser && !isLanding) { stampVersionFallback(); registerServiceWorker(); return; }
    if (isBrowser) {
      var list = document.getElementById("skillList");
      list.innerHTML = renderSkeletons(9);
      readStateFromHash();
      loadData(function () {
        buildThemeChips();
        initControls();
        syncControls();
        // Hold the skeleton briefly so the swap is never a flash.
        setTimeout(render, 220);
      });
    } else {
      loadData(function () {
        buildThemeGrid();
      });
    }
    registerServiceWorker();
  });

  // Fallback version stamp when data loads are not needed on this page.
  function stampVersionFallback() {
    fetch("assets/site.json").then(function (r) { return r.json(); }).then(function (site) {
      siteData = site;
      stampVersion();
    }).catch(function () {});
  }
})();

"use strict";

const { items, routes, date } = practiceData;
const get = id => document.getElementById(id);
const filters = ["search", "source", "group", "status"].map(get);
let selected;

function addOptions(id, values) {
  for (const value of [...new Set(values)].sort()) {
    get(id).add(new Option(value, value));
  }
}

function relatedNotes(item) {
  return sourceReviews.filter(note => note.routes.includes(item.route));
}

function showResearch(item) {
  const notes = relatedNotes(item);
  get("research").open = false;
  get("reviewCount").textContent = "Related research (" + notes.length + ") · What to recheck";
  renderNotes(get("reviews"), notes);
}

function renderNotes(container, notes) {
  container.replaceChildren();
  for (const note of notes) {
    const section = document.createElement("section");
    function addText(tag, content) {
      const node = document.createElement(tag);
      node.textContent = content;
      section.append(node);
      return node;
    }
    addText("h4", note.title);
    addText("p", "Checked " + note.checked).className = "review-date";
    addText("p", note.finding);
    addText("p", "Try next — " + note.idea);
    addText("p", "Recheck — " + note.trigger);
    for (const source of note.links) {
      const url = new URL(source.url);
      if (url.protocol !== "https:") throw new Error("Invalid source URL");
      const link = addText("a", source.label + " ↗");
      link.href = url.href;
      link.target = "_blank";
      link.rel = "noopener noreferrer";
    }
    container.append(section);
  }
}

function showPlan(item, button) {
  selected = item;
  get("plan").hidden = !item;
  get("skip").hidden = !item;
  if (!item) return;

  const previous = get("results").querySelector('[aria-pressed="true"]');
  if (previous) previous.setAttribute("aria-pressed", "false");
  button.setAttribute("aria-pressed", "true");

  const route = routes[item.route];
  showResearch(item);
  get("origin").textContent = item.source + " · " + item.groups.join(" / ");
  get("label").textContent = item.status;
  get("title").textContent = item.name;
  get("note").textContent = item.note || "";
  const link = get("external");
  link.hidden = !item.url;
  link.removeAttribute("href");
  if (item.url) {
    const url = new URL(item.url);
    if (url.protocol !== "https:") throw new Error("Invalid resource URL");
    link.href = url.href;
    link.textContent = "Open " + url.hostname + " ↗";
  }
  get("topic").textContent = route.title;
  get("task").textContent = route.exercise;
  get("check").textContent = route.check;
  get("lab").hidden = item.source !== "Social recommendations" && !item.groups.includes("Prompt practice");
  get("skill").textContent = "Skill · " + route.skill.replaceAll("-", " ");
  get("skill").href = "../../../" + route.skill + "/SKILL.md";
  get("casebook").textContent = "Casebook · Project " + route.project + " / Case " + String(route.case).padStart(2, "0");
}

function filterNotes(words, hasResources) {
  const matches = sourceReviews.filter(note => {
    const text = [note.title, note.finding, ...note.links.map(source => source.label)].join(" ").toLowerCase();
    return words.every(word => text.includes(word));
  });
  const index = get("noteIndex");
  index.hidden = !matches.length;
  index.open = !hasResources && matches.length > 0;
  get("noteTotal").textContent = "Research index · " + matches.length + " of " + sourceReviews.length + " notes";
  renderNotes(get("noteList"), matches);
}

function render() {
  const [query, source, group, status] = filters.map(input => input.value);
  const words = query.toLowerCase().trim().split(/\s+/);
  const rows = items.filter(item => {
    if (source && item.source !== source) return false;
    if (group && !item.groups.includes(group)) return false;
    if (status && item.status !== status) return false;
    const route = routes[item.route];
    const fields = [item.name, item.note, item.source, ...item.groups, route.title,
                    route.skill.replaceAll("-", " "), item.url];
    const haystack = fields.join(" ").toLowerCase();
    return words.every(word => haystack.includes(word));
  });
  filterNotes(words, rows.length > 0);
  get("count").textContent = rows.length + " of " + items.length + " resources";
  const list = get("results");
  list.replaceChildren();
  list.scrollTop = 0;
  if (!rows.length) {
    list.textContent = "No matching resources. Try a shorter search or reset the filters.";
    showPlan(null);
    return;
  }
  const fragment = document.createDocumentFragment();
  for (const item of rows) {
    const button = document.createElement("button");
    button.type = "button";
    button.setAttribute("aria-pressed", "false");
    button.setAttribute("aria-controls", "plan");
    const meta = document.createElement("small");
    meta.textContent = item.groups.join(" / ") + " · " + item.status;
    button.append(item.name, meta);
    button.addEventListener("click", () => {
      showPlan(item, button);
      if (matchMedia("(max-width: 54rem)").matches) get("plan").focus();
    });
    fragment.append(button);
  }
  list.append(fragment);
  showPlan(rows[0], list.firstElementChild);
}

function saveSheet() {
  const route = routes[selected.route];
  const lines = [
    "PROJECTS 39  /  " + route.title,
    selected.name + " · " + selected.status + " · " + date,
    get("origin").textContent, selected.note, selected.url,
    "", "Exercise", route.exercise, "", "Acceptance check", route.check,
    ...(get("lab").hidden ? [] : ["", ".agents/skills/automation-and-personal-systems/references/automation-and-migration-lab.md"]),
    "", ".agents/skills/" + route.skill + "/SKILL.md",
    "docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md", get("casebook").textContent,
    "", "RELATED RESEARCH · Check the original sources again for current claims.",
    ...relatedNotes(selected).flatMap(note => [
      "", note.title + " · Checked " + note.checked, note.finding,
      ...note.links.map(source => source.label + " — " + source.url),
      "Try next — " + note.idea, "Recheck — " + note.trigger
    ]),
    "", "My prediction and baseline", "", "Evidence, effective date and date checked",
    "", "Additional source or competing explanation", "", "Original idea to test",
    "", "Change and observed result", "", "Counterexample or remaining uncertainty",
    "", "Next attempt without hints", ""
  ];
  const link = document.createElement("a");
  link.href = URL.createObjectURL(new Blob([lines.join("\n")], {type: "text/plain;charset=utf-8"}));
  link.download = "practice-" + selected.route + ".txt";
  link.click();
  setTimeout(() => URL.revokeObjectURL(link.href), 1000);
}

addOptions("source", items.map(item => item.source));
addOptions("group", items.flatMap(item => item.groups));
addOptions("status", items.map(item => item.status));
get("date").textContent = "Catalog snapshot · " + date;
for (const input of filters) input.addEventListener("input", render);
get("reset").addEventListener("click", () => {
  for (const input of filters) input.value = "";
  render();
  get("search").focus();
});
get("save").addEventListener("click", saveSheet);
render();

import { designs, photoUrl } from "./designs.js";

const byId = (id) => document.getElementById(id);
const grid = byId("grid");
const swipe = byId("swipe");
const swipeCard = byId("swipe-open");
const swipePhotos = byId("swipe-photos");
const swipeMode = byId("swipe-mode");
const homeButton = byId("home");
const favoritesButton = byId("favorites-button");
const saveButton = byId("save");
const nextButton = byId("next");
const undoButton = byId("undo");
const dialog = byId("gallery-dialog");
const dialogBody = byId("dialog-body");
const closeDialog = byId("close-dialog");
const announcement = byId("announcement");
const phone = matchMedia("(max-width: 47.99rem)");
const storageKey = "kulay-love-finished-favorites";
const knownIds = new Set(designs.map(({ id }) => id));
const defaultView = () => phone.matches ? "swipe" : "grid";

let mode = defaultView();
let manualMode = false;
let index = 0;
let lastSwipe = null;
let storageAvailable = true;
let dialogTrigger;
let favoritesReturnId;
let contact = null;
let ignorePointerClick = false;

function readFavorites() {
  let raw;
  try {
    raw = localStorage.getItem(storageKey);
  } catch {
    storageAvailable = false;
    return new Set();
  }
  try {
    const stored = JSON.parse(raw ?? "[]");
    return new Set(Array.isArray(stored) ? stored.filter((id) => knownIds.has(id)) : []);
  } catch {
    return new Set();
  }
}

const favorites = readFavorites();
const gridButtons = new Map();

function make(tag, className, label) {
  const element = document.createElement(tag);
  if (className) element.className = className;
  if (label) element.textContent = label;
  return element;
}

function button(label, onClick, className) {
  const control = make("button", className, label);
  control.type = "button";
  control.addEventListener("click", onClick);
  return control;
}

function assignPhoto(image, [file, alt]) {
  image.src = photoUrl(file);
  image.alt = alt;
}

function updateSaveToggle(control, design) {
  const saved = favorites.has(design.id);
  control.textContent = saved ? "Saved" : "Save";
  control.setAttribute("aria-pressed", String(saved));
}

function saveToggle(design) {
  const control = button("Save", () => {
    const saved = !favorites.has(design.id);
    if (lastSwipe?.added === design.id) lastSwipe.added = null;
    setFavorite(design.id, saved);
    updateSaveToggle(control, design);
    announcement.textContent = saved ? `${design.title} saved.` : `${design.title} removed.`;
  });
  control.setAttribute("aria-label", `Save ${design.title}`);
  updateSaveToggle(control, design);
  return control;
}

function updateFavorites() {
  byId("favorites-count").textContent = favorites.size;
  for (const [design, control] of gridButtons) updateSaveToggle(control, design);
  const current = designs[index];
  if (current) {
    const saved = favorites.has(current.id);
    saveButton.textContent = saved ? "Keep saved" : "Save";
    saveButton.setAttribute("aria-label", saved
      ? `Keep ${current.title} saved and continue`
      : `Save ${current.title} and continue`);
  }
}

function setFavorite(id, saved) {
  if (saved) favorites.add(id);
  else favorites.delete(id);
  try {
    localStorage.setItem(storageKey, JSON.stringify([...favorites]));
    storageAvailable = true;
  } catch {
    storageAvailable = false;
  }
  updateFavorites();
}

function renderSwipe() {
  const design = designs[index];
  byId("end").hidden = Boolean(design);
  byId("swipe-design").hidden = !design;
  undoButton.disabled = !lastSwipe;
  if (design) {
    const { layout = "single", views = [{ photo: 0 }] } = design.swipe ?? {};
    swipePhotos.dataset.layout = layout;
    const frames = views.map(({ photo, rotation, framing }) => {
      const frame = make("span", "swipe-photo-frame");
      const source = design.photos[photo];
      let image;
      if (framing) {
        // A display window trims only verified surplus background. The source
        // photograph stays byte-for-byte intact and remains available in details.
        const ns = "http://www.w3.org/2000/svg";
        image = document.createElementNS(ns, "svg");
        image.setAttribute("viewBox", framing.window.join(" "));
        image.setAttribute("preserveAspectRatio", "xMidYMid meet");
        image.setAttribute("role", "img");
        image.setAttribute("aria-label", source[1]);
        const original = document.createElementNS(ns, "image");
        original.setAttribute("href", photoUrl(source[0]));
        original.setAttribute("width", framing.size[0]);
        original.setAttribute("height", framing.size[1]);
        image.append(original);
      } else {
        image = make("img");
        image.draggable = false;
        assignPhoto(image, source);
      }
      if (rotation) {
        image.setAttribute("class", "rotated-photo");
        image.style.setProperty("--rotation", `${rotation}deg`);
      }
      frame.append(image);
      return frame;
    });
    swipePhotos.replaceChildren(...frames);
    swipeCard.setAttribute("aria-label", `View ${design.title}`);
    byId("swipe-title").textContent = design.title;
    byId("progress").textContent = `${index + 1} of ${designs.length}`;
  }
  updateFavorites();
}

function showMode(nextMode) {
  const focused = document.activeElement;
  mode = nextMode;
  swipe.hidden = mode !== "swipe";
  grid.hidden = mode !== "grid";
  undoButton.hidden = mode !== "swipe";
  swipeMode.setAttribute("aria-pressed", String(mode === "swipe"));
  homeButton.hidden = mode === "grid";
  if (mode === "grid" && (swipe.contains(focused) || focused === homeButton)) swipeMode.focus();
  if (mode === "swipe" && (grid.contains(focused) || focused === swipeMode)) swipeCard.focus();
}

function describePosition() {
  return designs[index]
    ? `${designs[index].title}, ${index + 1} of ${designs.length}.`
    : "You’ve seen every design.";
}

function advance(save) {
  const design = designs[index];
  if (!design) return;
  const added = save && !favorites.has(design.id);
  lastSwipe = { index, added: added ? design.id : null };
  if (added) setFavorite(design.id, true);
  const hadSwipeFocus = byId("swipe-design").contains(document.activeElement);
  index += 1;
  renderSwipe();
  if (!designs[index] && hadSwipeFocus) byId("review").focus();
  const result = save ? (added ? `${design.title} saved. ` : `${design.title} is already saved. `) : "";
  announcement.textContent = result + describePosition();
}

function openDesignButton(design, fromFavorites = false) {
  const control = button("", () => openDetails(design, control, fromFavorites), "design-open");
  control.setAttribute("aria-label", `View ${design.title}`);
  control.setAttribute("aria-haspopup", "dialog");
  const image = make("img", "cover");
  image.loading = "lazy";
  assignPhoto(image, design.photos[0]);
  control.append(image, make("span", "design-title", design.title));
  return control;
}

function renderGrid() {
  for (const design of designs) {
    const card = make("article", "catalog-card");
    const actions = make("div", "card-actions");
    const control = saveToggle(design);
    gridButtons.set(design, control);
    actions.append(control);
    card.append(openDesignButton(design), actions);
    grid.append(card);
  }
}

function showDialog(title, trigger) {
  byId("dialog-title").textContent = title;
  if (!dialog.open) {
    dialogTrigger = trigger;
    dialog.showModal();
  }
  dialog.scrollTop = 0;
  closeDialog.focus({ preventScroll: true });
}

function renderFavorites(trigger, focusId) {
  const note = storageAvailable
    ? "Favorites are saved in this browser on this device."
    : "This browser can’t save favorites across visits. Your picks are kept for this visit.";
  dialogBody.replaceChildren(make("p", "", note));
  const saved = designs.filter((design) => favorites.has(design.id));
  const list = make("ul", "favorite-list");
  let returnFocus;

  for (const [position, design] of saved.entries()) {
    const row = make("li", "favorite-row");
    const open = openDesignButton(design, true);
    const remove = button("Remove", () => {
      if (lastSwipe?.added === design.id) lastSwipe.added = null;
      setFavorite(design.id, false);
      renderFavorites(trigger, (saved[position + 1] ?? saved[position - 1])?.id);
    });
    remove.setAttribute("aria-label", `Remove ${design.title} from favorites`);
    if (design.id === focusId) returnFocus = open;
    row.append(open, remove);
    list.append(row);
  }

  dialogBody.append(saved.length ? list : make("p", "", "You haven’t saved any designs yet."));
  showDialog("Favorites", trigger);
  returnFocus?.focus();
}

function openDetails(design, trigger, fromFavorites = false) {
  const description = design.category === "Grocery bag holder"
    ? "Grocery bag holder · Hangs up to store plastic bags so you can pull one out to use again."
    : design.category;
  const actions = make("div", "dialog-actions");
  if (fromFavorites) {
    favoritesReturnId = design.id;
    actions.append(button("Back to favorites", () => renderFavorites(dialogTrigger, favoritesReturnId)));
  }
  actions.append(saveToggle(design));

  const photos = make("div", "detail-photos");
  for (const photo of design.photos) {
    const figure = make("figure");
    const link = make("a");
    link.href = photoUrl(photo[0]);
    link.target = "_blank";
    link.rel = "noopener";
    const image = make("img");
    image.loading = "lazy";
    assignPhoto(image, photo);
    link.append(image);
    figure.append(link, make("figcaption", "", photo[2]));
    photos.append(figure);
  }
  dialogBody.replaceChildren(make("p", "", description), actions, photos);
  showDialog(design.title, trigger);
}

swipeCard.addEventListener("pointerdown", (event) => {
  ignorePointerClick = false;
  if (event.pointerType !== "touch") return;
  contact = event.isPrimary
    ? { id: event.pointerId, x: event.clientX, y: event.clientY, axis: null }
    : null;
});

swipeCard.addEventListener("pointermove", (event) => {
  if (contact?.id !== event.pointerId || contact.axis) return;
  const dx = Math.abs(event.clientX - contact.x);
  const dy = Math.abs(event.clientY - contact.y);
  if (Math.max(dx, dy) < 12) return;
  contact.axis = dx > dy * 1.4 ? "horizontal" : "vertical";
});

swipeCard.addEventListener("pointerup", (event) => {
  if (contact?.id !== event.pointerId) return;
  const dx = event.clientX - contact.x;
  const dy = event.clientY - contact.y;
  const { axis } = contact;
  const horizontal = axis !== "vertical" && Math.abs(dx) > Math.abs(dy) * 1.4;
  const vertical = axis !== "horizontal" && Math.abs(dy) > Math.abs(dx) * 1.4;
  contact = null;
  ignorePointerClick = Boolean(axis) || Math.hypot(dx, dy) >= 12;
  if (vertical && dy <= -52) advance(false);
  else if (horizontal && Math.abs(dx) >= 52) advance(dx > 0);
});

swipeCard.addEventListener("pointercancel", (event) => {
  if (contact?.id === event.pointerId) contact = null;
});

swipeCard.addEventListener("click", (event) => {
  const suppress = ignorePointerClick && event.detail !== 0;
  ignorePointerClick = false;
  if (!suppress && designs[index]) openDetails(designs[index], swipeCard);
});

for (const [control, selectedMode] of [[swipeMode, "swipe"], [homeButton, "grid"]]) {
  control.addEventListener("click", () => {
    manualMode = true;
    showMode(selectedMode);
  });
}
phone.addEventListener("change", () => {
  if (!manualMode) showMode(defaultView());
});

nextButton.addEventListener("click", () => advance(false));
saveButton.addEventListener("click", () => advance(true));
undoButton.addEventListener("click", () => {
  if (!lastSwipe) return;
  const { index: previousIndex, added } = lastSwipe;
  if (added) setFavorite(added, false);
  index = previousIndex;
  lastSwipe = null;
  renderSwipe();
  swipeCard.focus();
  announcement.textContent = `Undone. ${describePosition()}`;
});
byId("restart").addEventListener("click", () => {
  index = 0;
  lastSwipe = null;
  renderSwipe();
  swipeCard.focus();
  announcement.textContent = describePosition();
});
favoritesButton.addEventListener("click", () => renderFavorites(favoritesButton));
byId("review").addEventListener("click", (event) => renderFavorites(event.currentTarget));
closeDialog.addEventListener("click", () => dialog.close());
dialog.addEventListener("close", () => {
  if (dialogTrigger?.getClientRects().length) dialogTrigger.focus({ preventScroll: true });
  else favoritesButton.focus({ preventScroll: true });
});

renderGrid();
renderSwipe();
showMode(mode);
byId("browse").hidden = false;
favoritesButton.hidden = false;
byId("fallback").hidden = true;

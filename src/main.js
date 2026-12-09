import "@fontsource/barlow-condensed/700.css";
import "@fontsource/barlow-condensed/800.css";
import "@fontsource/inter/400.css";
import "@fontsource/inter/500.css";
import "@fontsource/inter/600.css";
import "bootstrap-icons/font/bootstrap-icons.css";
import "./styles.css";
import { site } from "./contact.js";

const toggle = document.querySelector(".nav-toggle");
const nav = document.querySelector("#site-nav");
const menuQuery = window.matchMedia("(max-width: 860px)");

function setMenu(open) {
  const mobile = menuQuery.matches;
  const next = mobile ? open : false;
  toggle.setAttribute("aria-expanded", String(next));
  nav.classList.toggle("is-open", next);
  toggle.querySelector(".visually-hidden").textContent = next ? "Close menu" : "Open menu";
  document.body.classList.toggle("nav-open", next);
  if (!mobile || next) nav.removeAttribute("inert");
  else nav.setAttribute("inert", "");
}

toggle.addEventListener("click", () => {
  const open = toggle.getAttribute("aria-expanded") === "true";
  setMenu(!open);
  if (!open) nav.querySelector("a")?.focus();
});

nav.addEventListener("click", (event) => {
  if (event.target.closest("a")) setMenu(false);
});

document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
    setMenu(false);
    toggle.focus();
  }
});

document.addEventListener("click", (event) => {
  if (toggle.getAttribute("aria-expanded") !== "true") return;
  if (event.target.closest("#site-nav, .nav-toggle")) return;
  setMenu(false);
});

menuQuery.addEventListener("change", () => setMenu(false));
setMenu(false);

const header = document.querySelector(".site-header");

function syncHeader() {
  const atTop = window.scrollY <= 2;
  header.classList.toggle("is-away", !atTop);
  if (!atTop && toggle.getAttribute("aria-expanded") === "true") setMenu(false);
}

window.addEventListener("scroll", syncHeader, { passive: true });
syncHeader();

const compare = document.querySelector("[data-compare]");
const compareInput = compare.querySelector('input[type="range"]');
const compareStage = compare.querySelector(".compare__stage");

function describeCompare(value) {
  if (value <= 8) return "Mostly the repaired surface";
  if (value >= 92) return "Mostly the dent";
  return `${value} percent of the view shows the dent, and the rest shows the repair`;
}

function setCompare(value) {
  const next = Math.min(100, Math.max(0, Math.round(Number(value))));
  compare.style.setProperty("--pos", `${next}%`);
  compare.classList.add("is-ready");
  compareInput.value = String(next);
  compareInput.setAttribute("aria-valuenow", String(next));
  compareInput.setAttribute("aria-valuetext", describeCompare(next));
}

compareInput.addEventListener("input", () => setCompare(compareInput.value));

function positionFromEvent(event) {
  const rect = compareStage.getBoundingClientRect();
  if (!rect.width) return;
  setCompare(((event.clientX - rect.left) / rect.width) * 100);
}

compareStage.addEventListener("pointerdown", (event) => {
  if (event.button !== 0) return;
  compareStage.setPointerCapture(event.pointerId);
  positionFromEvent(event);
});

compareStage.addEventListener("pointermove", (event) => {
  if (!compareStage.hasPointerCapture(event.pointerId)) return;
  positionFromEvent(event);
});

setCompare(compareInput.value);

const form = document.querySelector("#estimate-form");
const formError = document.querySelector("#form-error");

form.addEventListener("submit", (event) => {
  event.preventDefault();
  formError.hidden = true;
  if (!form.reportValidity()) return;

  const data = new FormData(form);
  const body = [
    `Name: ${data.get("name")}`,
    `Vehicle: ${data.get("vehicle")}`,
    `Damage type: ${data.get("damage")}`,
    `ZIP code: ${data.get("zip")}`,
    "",
    String(data.get("details") || ""),
    "",
    "Photos: I will attach photos of the damage in my email app before sending this message.",
  ].join("\n");

  const mailto = `mailto:${site.email}?subject=${encodeURIComponent(site.emailSubject)}&body=${encodeURIComponent(body)}`;
  window.location.href = mailto;
});

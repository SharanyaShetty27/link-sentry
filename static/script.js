const form = document.getElementById("scan-form");
const input = document.getElementById("url-input");
const button = document.getElementById("scan-button");
const loading = document.getElementById("loading");
const errorBox = document.getElementById("error");
const result = document.getElementById("result");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  errorBox.classList.add("hidden");
  result.classList.add("hidden");
  loading.classList.remove("hidden");
  button.disabled = true;

  try {
    const response = await fetch("/scan", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({url: input.value})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Unable to scan this URL.");
    showResult(data);
  } catch (error) {
    errorBox.textContent = error.message || "Something went wrong. Please try again.";
    errorBox.classList.remove("hidden");
  } finally {
    loading.classList.add("hidden");
    button.disabled = false;
  }
});

function showResult(data) {
  document.getElementById("score").textContent = data.risk_score;
  document.getElementById("summary").textContent = data.summary;
  document.getElementById("domain").textContent = data.domain;
  document.getElementById("checks-count").textContent =
    `${data.checks_triggered} check${data.checks_triggered === 1 ? "" : "s"} triggered`;
  document.getElementById("disclaimer").textContent = data.disclaimer;

  const pill = document.getElementById("risk-pill");
  pill.textContent = data.risk_label;
  pill.className = `risk-pill ${data.risk_level}`;

  const fill = document.getElementById("score-fill");
  fill.style.width = `${data.risk_score}%`;
  fill.className = data.risk_level;

  const list = document.getElementById("reasons");
  list.replaceChildren();
  data.reasons.forEach((reason) => {
    const item = document.createElement("li");
    const mark = document.createElement("span");
    mark.className = "reason-mark";
    mark.textContent = "!";
    const message = document.createElement("span");
    message.textContent = reason.message;
    const points = document.createElement("span");
    points.className = "reason-points";
    points.textContent = `+${reason.points}`;
    item.append(mark, message, points);
    list.appendChild(item);
  });
  document.getElementById("no-reasons").classList.toggle("hidden", data.reasons.length > 0);
  result.classList.remove("hidden");
  result.scrollIntoView({behavior: "smooth", block: "nearest"});
}

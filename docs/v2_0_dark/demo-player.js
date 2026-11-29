"use strict";
(() => {
  const demos = window.AGENTDOG_DEMOS || [];
  const video = document.getElementById("featured-demo");
  if (!video || !demos.length) return;
  const source = document.getElementById("demo-video-source");
  const shell = document.getElementById("demo-video-shell");
  const playButton = document.getElementById("demo-play-button");
  const playLabel = document.getElementById("demo-play-label");
  const error = document.getElementById("demo-error");
  let pageLanguage = "en";
  let videoLanguage = "en";
  let selected = "textile";
  let sourcePath = source.getAttribute("src");
  let sourceGeneration = 0;
  const tr = (value) => value[pageLanguage];
  const t = (en, zh) => (pageLanguage === "zh" ? zh : en);

  function render() {
    const demo = demos.find((item) => item.id === selected);
    document.getElementById("demo-active-title").textContent = tr(demo.title);
    document.getElementById("demo-active-description").textContent = tr(
      demo.description,
    );
    document.getElementById("demo-video-language").textContent =
      videoLanguage === "zh" ? "中文" : "English";
    document
      .getElementById("demo-panel")
      .setAttribute("aria-labelledby", `demo-tab-${selected}`);
    video.setAttribute(
      "aria-label",
      t("Scenario demo: ", "场景演示：") + tr(demo.title),
    );
    document.querySelectorAll("[data-demo]").forEach((button) => {
      const active = button.dataset.demo === selected;
      button.classList.toggle("active", active);
      button.setAttribute("aria-selected", String(active));
      button.tabIndex = active ? 0 : -1;
    });
    document.querySelectorAll("[data-demo-language]").forEach((button) => {
      const active = button.dataset.demoLanguage === videoLanguage;
      button.classList.toggle("active", active);
      button.setAttribute("aria-pressed", String(active));
    });
    for (const item of demos)
      document.getElementById(`demo-thumb-${item.id}`).src =
        `assets/demos/${item.id}-${videoLanguage}.webp`;
    const path = `assets/demos/${selected}-${videoLanguage}.mp4`;
    if (path !== sourcePath) {
      sourceGeneration += 1;
      video.pause();
      sourcePath = path;
      source.src = path;
      video.poster = `assets/demos/${selected}-${videoLanguage}.webp`;
      document.getElementById("demo-captions-en").src =
        `assets/demos/${selected}-en.vtt`;
      document.getElementById("demo-captions-zh").src =
        `assets/demos/${selected}-zh.vtt`;
      shell.classList.remove("has-started", "is-ended");
      playButton.disabled = false;
      error.hidden = true;
      video.load();
    }
    document.getElementById("demo-open-video").href = path;
    playLabel.textContent = video.ended
      ? t("Replay demo", "重新播放")
      : t("Play demo", "播放演示");
    playButton.setAttribute(
      "aria-label",
      t("Play demo: ", "播放演示：") + tr(demo.title),
    );
    const highlights = document.getElementById("demo-takeaways");
    highlights.replaceChildren();
    demo.highlights.forEach((highlight, index) => {
      const item = document.createElement("span");
      const mark = document.createElement("i");
      mark.setAttribute("aria-hidden", "true");
      mark.textContent = index === 0 ? "◇" : index === 1 ? "⌁" : "!";
      const text = document.createElement("span");
      text.textContent = tr(highlight);
      item.append(mark, text);
      highlights.append(item);
    });
    const transcript = document.getElementById("demo-transcript");
    transcript.replaceChildren();
    demo.transcript.forEach((step) => {
      const item = document.createElement("li");
      item.textContent = tr(step);
      transcript.append(item);
    });
  }

  document.querySelectorAll("[data-demo]").forEach((button) => {
    button.addEventListener("click", () => {
      selected = button.dataset.demo;
      render();
    });
    button.addEventListener("keydown", (event) => {
      if (!["ArrowLeft", "ArrowRight", "Home", "End"].includes(event.key))
        return;
      event.preventDefault();
      const buttons = [...document.querySelectorAll("[data-demo]")];
      let index = buttons.indexOf(button);
      if (event.key === "Home") index = 0;
      else if (event.key === "End") index = buttons.length - 1;
      else
        index =
          (index + (event.key === "ArrowRight" ? 1 : -1) + buttons.length) %
          buttons.length;
      buttons[index].click();
      buttons[index].focus();
    });
  });
  document.querySelectorAll("[data-demo-language]").forEach((button) =>
    button.addEventListener("click", () => {
      videoLanguage = button.dataset.demoLanguage;
      render();
    }),
  );
  playButton.addEventListener("click", async () => {
    const generation = sourceGeneration;
    playButton.disabled = true;
    error.hidden = true;
    if (video.ended) video.currentTime = 0;
    try {
      await video.play();
    } catch (reason) {
      if (generation === sourceGeneration && reason.name !== "AbortError")
        error.hidden = false;
    } finally {
      if (generation === sourceGeneration) playButton.disabled = false;
    }
  });
  video.addEventListener("play", () => {
    shell.classList.add("has-started");
    shell.classList.remove("is-ended");
    error.hidden = true;
  });
  video.addEventListener("ended", () => {
    shell.classList.add("is-ended");
    playLabel.textContent = t("Replay demo", "重新播放");
    playButton.disabled = false;
  });
  video.addEventListener("error", () => {
    if (video.error) error.hidden = false;
    playButton.disabled = false;
  });
  document.addEventListener("visibilitychange", () => {
    if (document.hidden) video.pause();
  });
  window.AgentDoGDemo = {
    setPageLanguage(next) {
      if (pageLanguage !== next) videoLanguage = next;
      pageLanguage = next;
      render();
    },
  };
  render();
})();

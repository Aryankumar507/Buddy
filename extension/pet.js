// Draws the character on web pages. It reads nothing from the page
(() => {
  const host = document.createElement("div");
  const root = host.attachShadow({ mode: "closed" });
  root.innerHTML = `
  <style>
    #pet { position: fixed; z-index: 2147483647; bottom: 8px; left: 80%; width: 64px; height: 82px;
      cursor: pointer; transition: left 3s ease-in-out; font: 13px/1.4 system-ui, sans-serif; }
    #body { position: absolute; inset: 0; animation: bob 1.6s ease-in-out infinite alternate; }
    #head { position: absolute; top: 12px; width: 64px; height: 54px; border-radius: 46%; background: #8b6cff; }
    .bow { position: absolute; top: 2px; left: 36px; width: 0; height: 0; border: 11px solid transparent;
      border-left-color: #ff6fae; border-right-color: #ff6fae; border-width: 9px 13px; }
    .eye { position: absolute; top: 30px; width: 10px; height: 13px; border-radius: 50%; background: #fff; }
    .cheek { position: absolute; top: 46px; width: 10px; height: 6px; border-radius: 50%; background: #ff9ec7; }
    #mouth { position: absolute; top: 49px; left: 27px; width: 10px; height: 4px; border-radius: 6px; background: #fff; }
    .leg { position: absolute; top: 63px; width: 9px; height: 16px; border-radius: 6px; background: #8b6cff; }
    #bubble { position: absolute; bottom: 88px; right: 0; width: max-content; max-width: 220px;
      padding: 8px 12px; border-radius: 14px; background: #fff; color: #222; box-shadow: 0 2px 10px #0004; }
    #bubble:empty { display: none; }
    [data-state="off"] .eye, [data-state="sleeping"] .eye { height: 3px; margin-top: 5px; }
    [data-state="listening"] #head { outline: 4px solid #7dffe0; }
    [data-state="thinking"] #body { animation-duration: .35s; }
    [data-state="speaking"] #mouth { animation: talk .2s infinite alternate; }
    @keyframes bob { to { transform: translateY(-7px); } }
    @keyframes talk { to { height: 11px; } }
    @media (prefers-reduced-motion: reduce) { * { animation: none !important; transition: none !important; } }
  </style>
  <div id="pet" data-state="off" title="Poke me">
    <div id="bubble"></div>
    <div id="body">
      <div id="head"></div><div class="bow"></div>
      <div class="eye" style="left:16px"></div><div class="eye" style="left:38px"></div>
      <div class="cheek" style="left:8px"></div><div class="cheek" style="left:46px"></div>
      <div id="mouth"></div>
      <div class="leg" style="left:18px"></div><div class="leg" style="left:37px"></div>
    </div>
  </div>`;
  document.documentElement.append(host);
  const pet = root.getElementById("pet");

  function update(data) {
    if (!data) return;
    pet.dataset.state = data.state;
    root.getElementById("bubble").textContent = data.bubble;
  }
  chrome.storage.local.get("pet").then((saved) => update(saved.pet));
  chrome.storage.onChanged.addListener((changes) => update(changes.pet?.newValue));

  pet.onclick = () => chrome.runtime.sendMessage({ type: "tap" });

  // Wander along the bottom, but stand still while talking with you
  setInterval(() => {
    if (["off", "sleeping"].includes(pet.dataset.state) && !pet.matches(":hover")) {
      pet.style.left = `${25 + Math.random() * 65}%`;
    }
  }, 6000);
})();

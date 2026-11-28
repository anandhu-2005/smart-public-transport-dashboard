/**
 * SmartTransit AI - Minimalist Route Engine & Frontend Visualizer
 * ===============================================================
 * Architecture:
 * - Color Theory: Pure black obsidian canvas (#0c0b0a), warm charcoal surfaces (#161514),
 *   subtle borders, and golden ratio harmony (Golden Amber, Jade Teal, Orchid, Lime, Iris).
 * - Zero emojis throughout UI and canvas: Crisp SVG vector icons & typography.
 * - Interactive Canvas: Pan, zoom, smooth drag-and-drop, link creation rubberband, node context action menu.
 * - Mathematical precision: Golden Ratio spatial scaling and high accessibility contrast.
 */

// SVG Icon templates for dynamic rendering (replaces all emojis)
const ICONS = {
  metro: `<svg class="ui-icon-inline" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="4" y="3" width="16" height="16" rx="2"/><path d="M4 11h16M12 3v8M8 15h.01M16 15h.01M6 19l-2 2M18 19l2 2"/></svg>`,
  ebus: `<svg class="ui-icon-inline" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M19 17h2V8a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v9h2"/><path d="M7 17a2 2 0 1 0 0-4 2 2 0 0 0 0 4ZM17 17a2 2 0 1 0 0-4 2 2 0 0 0 0 4ZM13 7l-2 4h3l-2 4"/></svg>`,
  dbus: `<svg class="ui-icon-inline" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="4" width="18" height="14" rx="2"/><path d="M3 10h18M7 18v2M17 18v2M7 14h.01M17 14h.01"/></svg>`,
  auto: `<svg class="ui-icon-inline" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><polygon points="12 8 8 16 16 16"/></svg>`,
  transit: `<svg class="ui-icon-inline" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="3"/><path d="M12 2v7M12 15v7"/></svg>`,
  speed: `<svg class="ui-icon-inline" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>`,
  fare: `<svg class="ui-icon-inline" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="4" width="20" height="16" rx="2"/><line x1="2" y1="10" x2="22" y2="10"/><circle cx="12" cy="15" r="2"/></svg>`,
  distance: `<svg class="ui-icon-inline" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="6" cy="18" r="3"/><circle cx="18" cy="6" r="3"/><path d="M6 15v-3a6 6 0 0 1 6-6h3"/></svg>`,
  leaf: `<svg class="ui-icon-inline" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z"/><path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/></svg>`,
  tree: `<svg class="ui-icon-inline" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22v-6M12 16L7 9h3L8 4l4-2 4 2-2 5h3l-5 7z"/></svg>`,
  battery: `<svg class="ui-icon-inline" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="7" width="16" height="10" rx="2"/><line x1="20" y1="11" x2="22" y2="11"/><line x1="6" y1="11" x2="6" y2="13"/><line x1="10" y1="11" x2="10" y2="13"/></svg>`,
  city: `<svg class="ui-icon-inline" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 21h18M6 21V9a2 2 0 0 1 2-2h3v14M13 21V5a2 2 0 0 1 2-2h3a2 2 0 0 1 2 2v16"/></svg>`,
  car: `<svg class="ui-icon-inline" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 17h14M6 10l2-5h8l2 5M4 14h16M7 17a2 2 0 1 0 0-4 2 2 0 0 0 0 4ZM17 17a2 2 0 1 0 0-4 2 2 0 0 0 0 4Z"/></svg>`,
  arrowRight: `<svg class="ui-icon-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M12 5l7 7-7 7"/></svg>`,
  star: `<svg class="ui-icon-inline" viewBox="0 0 24 24" fill="currentColor"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>`,
  check: `<svg class="ui-icon-inline" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"/></svg>`,
  close: `<svg class="ui-icon-inline" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>`,
  info: `<svg class="ui-icon-inline" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/></svg>`
};

// Mode metadata based on Golden Ratio Harmonic Hue Spacing
const MODE_META = {
  "Electric Rail": {
    color: "#0d9488",
    colorBright: "#14b8a6",
    glow: "rgba(20, 184, 166, 0.45)",
    iconSvg: ICONS.metro,
    label: "Metro Rail",
    typeCode: "METRO"
  },
  "EV Bus": {
    color: "#d946ef",
    colorBright: "#e879f9",
    glow: "rgba(217, 70, 239, 0.45)",
    iconSvg: ICONS.ebus,
    label: "EV City Bus",
    typeCode: "EV-BUS"
  },
  "Combustion Bus": {
    color: "#84cc16",
    colorBright: "#a3e635",
    glow: "rgba(132, 204, 22, 0.45)",
    iconSvg: ICONS.dbus,
    label: "Diesel Bus",
    typeCode: "D-BUS"
  },
  "Light Motor": {
    color: "#818cf8",
    colorBright: "#a5b4fc",
    glow: "rgba(129, 140, 248, 0.45)",
    iconSvg: ICONS.auto,
    label: "Auto / Cab",
    typeCode: "CAB"
  },
  "default": {
    color: "#f59e0b",
    colorBright: "#fbbf24",
    glow: "rgba(245, 158, 11, 0.4)",
    iconSvg: ICONS.transit,
    label: "Transit Lane",
    typeCode: "TRANSIT"
  }
};

// Application State
const state = {
  stops: [],
  connections: [],
  vehicles: [],
  originId: "S1",
  destId: "S6",
  criteria: "time",
  activeJourney: null,
  activeSdg: null,
  comparisons: null,

  // Canvas Viewport & Interactivity
  scale: 1,
  panX: 0,
  panY: 0,
  isPanning: false,
  startPan: { x: 0, y: 0 },
  draggingNode: null,
  hasDragged: false,
  hoveredNode: null,
  hoveredConnection: null,
  selectedNode: null,

  // In-Canvas Rubberband Link Drawing
  isDrawingLink: false,
  linkingSourceNode: null,
  rubberbandEndPos: { x: 0, y: 0 },

  // Kinetic Progress & Animations
  pulseProgress: 0,
  pathWaveProgress: 0,
  pathWaveActive: false,
  waveStartTime: 0
};

// DOM Elements
const canvas = document.getElementById("networkCanvas");
const ctx = canvas.getContext("2d");
const canvasContainer = document.getElementById("canvasContainer");
const tooltip = document.getElementById("mapTooltip");

// Floating Radial Context Menu & Popover
const nodeContextBar = document.getElementById("nodeContextBar");
const btnCtxConnect = document.getElementById("btnCtxConnect");
const btnCtxOrigin = document.getElementById("btnCtxOrigin");
const btnCtxDest = document.getElementById("btnCtxDest");
const btnCtxDelete = document.getElementById("btnCtxDelete");

const quickConnectPopover = document.getElementById("quickConnectPopover");
const qcTitle = document.getElementById("qcTitle");
const qcVehicle = document.getElementById("qcVehicle");
const qcDistance = document.getElementById("qcDistance");
const qcBtnCancel = document.getElementById("qcBtnCancel");
const qcBtnConfirm = document.getElementById("qcBtnConfirm");

let pendingConnection = null;

// Left Panel Controls
const selectOrigin = document.getElementById("selectOrigin");
const selectDest = document.getElementById("selectDest");
const btnSwapStops = document.getElementById("btnSwapStops");
const routeForm = document.getElementById("routeForm");
const criteriaMatrixGrid = document.getElementById("criteriaMatrixGrid");
const modesList = document.getElementById("modesList");
const networkSummaryBadge = document.getElementById("networkSummaryBadge");

// Right Panel Metrics
const valTotalTime = document.getElementById("valTotalTime");
const valTotalFare = document.getElementById("valTotalFare");
const valTotalDist = document.getElementById("valTotalDist");
const valTotalCo2 = document.getElementById("valTotalCo2");
const segmentsList = document.getElementById("segmentsList");
const sdgContainer = document.getElementById("sdgContainer");

// ==========================================================================
// Initialization
// ==========================================================================
document.addEventListener("DOMContentLoaded", () => {
  setupCanvasDimensions();
  window.addEventListener("resize", setupCanvasDimensions);

  initEventListeners();
  fetchNetworkData().then(() => {
    runRouteSearch(true);
  });

  startAnimationLoop();
});

function setupCanvasDimensions() {
  const rect = canvasContainer.getBoundingClientRect();
  const dpr = window.devicePixelRatio || 1;
  canvas.width = rect.width * dpr;
  canvas.height = rect.height * dpr;
  ctx.resetTransform();
  ctx.scale(dpr, dpr);
}

// ==========================================================================
// Data Fetching & Sync
// ==========================================================================
async function fetchNetworkData() {
  try {
    const res = await fetch("/api/network");
    if (!res.ok) throw new Error("Failed to load network topology");
    const data = await res.json();

    state.stops = data.stops || [];
    state.connections = data.connections || [];
    state.vehicles = data.vehicles || [];

    updateNetworkSummary(data.total_stops, data.total_connections);
    populateSelectDropdowns();
    renderVehicleCatalog();
    fitCanvasView();
  } catch (err) {
    showToast("Error loading transit network: " + err.message, "error");
  }
}

async function runRouteSearch(triggerWave = true) {
  if (!state.originId || !state.destId) return;

  if (state.originId === state.destId) {
    showToast("Origin and Destination stations must be distinct", "error");
    return;
  }

  try {
    const res = await fetch("/api/route", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        origin: state.originId,
        destination: state.destId,
        criteria: state.criteria
      })
    });

    if (!res.ok) {
      const err = await res.json();
      throw new Error(err.error || "Route calculation failed");
    }

    const data = await res.json();
    state.activeJourney = data.journey;
    state.activeSdg = data.sdg_impact;

    renderItinerary(data.journey);
    renderSdgReport(data.sdg_impact, data.journey);

    if (triggerWave) {
      state.pathWaveActive = true;
      state.pathWaveProgress = 0;
      state.waveStartTime = performance.now();
    }

    fetchComparisonMatrix();
    showToast(`Optimal route found: ${data.journey.total_time_mins} mins, ₹${data.journey.total_fare.toFixed(0)}`, "success");
  } catch (err) {
    showToast(err.message, "error");
  }
}

async function fetchComparisonMatrix() {
  try {
    const res = await fetch("/api/compare", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        origin: state.originId,
        destination: state.destId
      })
    });

    if (res.ok) {
      const data = await res.json();
      state.comparisons = data.comparisons;
      renderComparisonMatrix(data.comparisons);
    }
  } catch (e) {
    console.error("Comparison fetch error:", e);
  }
}

// ==========================================================================
// UI Rendering (Clean Minimalist Vector Architecture)
// ==========================================================================
function updateNetworkSummary(totalStops, totalConnections) {
  if (networkSummaryBadge) {
    networkSummaryBadge.textContent = `${totalStops} Stations • ${totalConnections} Active Lanes`;
  }
}

function populateSelectDropdowns() {
  const optionsHtml = state.stops.map(s => `<option value="${s.id}">[${s.id}] ${s.name}</option>`).join("");
  selectOrigin.innerHTML = optionsHtml;
  selectDest.innerHTML = optionsHtml;

  const connOrigin = document.getElementById("connOrigin");
  const connDest = document.getElementById("connDest");
  if (connOrigin) connOrigin.innerHTML = optionsHtml;
  if (connDest) connDest.innerHTML = optionsHtml;

  if (state.stops.some(s => s.id === state.originId)) selectOrigin.value = state.originId;
  if (state.stops.some(s => s.id === state.destId)) selectDest.value = state.destId;
}

function renderVehicleCatalog() {
  if (!modesList) return;
  const rows = state.vehicles.map(v => {
    const meta = MODE_META[v.type] || MODE_META["default"];
    return `
      <tr>
        <td class="mode-col-name">
          <div class="mode-cell-wrap">
            <span class="mode-dot" style="background: ${meta.color}; box-shadow: 0 0 8px ${meta.glow}"></span>
            <span class="mode-icon-mini">${meta.iconSvg}</span>
            <span class="mode-title-txt">${v.name}</span>
          </div>
        </td>
        <td class="mode-col-stat mono-val co2-stat">${v.emission_factor}g</td>
        <td class="mode-col-stat mono-val fare-stat">₹${v.base_fare_rate}</td>
        <td class="mode-col-stat mono-val speed-stat">${v.avg_speed_kmh} <span class="unit-stat">km/h</span></td>
      </tr>
    `;
  }).join("");

  modesList.innerHTML = `
    <table class="modes-table">
      <thead>
        <tr>
          <th>Mode</th>
          <th>CO₂/km</th>
          <th>Fare/km</th>
          <th>Speed</th>
        </tr>
      </thead>
      <tbody>
        ${rows}
      </tbody>
    </table>
  `;

  const vehiclesOpts = state.vehicles.map(v =>
    `<option value="${v.id}">${v.name} (${v.type})</option>`
  ).join("");

  const connVehicle = document.getElementById("connVehicle");
  if (connVehicle) connVehicle.innerHTML = vehiclesOpts;
  if (qcVehicle) qcVehicle.innerHTML = vehiclesOpts;
}

function renderItinerary(journey) {
  if (!journey) return;
  valTotalTime.textContent = `${journey.total_time_mins}m`;
  valTotalFare.textContent = `₹${journey.total_fare.toFixed(0)}`;
  valTotalDist.textContent = `${journey.total_distance_km}km`;
  valTotalCo2.textContent = `${journey.total_co2_grams}g`;

  if (!journey.segments || journey.segments.length === 0) {
    segmentsList.innerHTML = `<div class="empty-state"><p>No transit segments found.</p></div>`;
    return;
  }

  segmentsList.innerHTML = journey.segments.map((seg, idx) => {
    const meta = MODE_META[seg.vehicle.type] || MODE_META["default"];
    return `
      <div class="segment-card" style="border-left-color: ${meta.color}">
        <div class="segment-header">
          <span class="step-badge">Leg ${idx + 1} • Dedicated Lane</span>
          <span class="mode-badge" style="background: ${meta.color}22; color: ${meta.colorBright}; border: 1px solid ${meta.color}66;">
            ${meta.iconSvg} ${seg.vehicle.name}
          </span>
        </div>
        <div class="segment-route">
          <span>${seg.origin_name}</span>
          <span class="route-arrow">${ICONS.arrowRight}</span>
          <span>${seg.destination_name}</span>
        </div>
        <div class="segment-stats">
          <div class="seg-stat-item">
            <span class="seg-stat-val">${seg.travel_time_mins} min</span>
            <span class="seg-stat-lbl">Duration</span>
          </div>
          <div class="seg-stat-item">
            <span class="seg-stat-val">₹${seg.fare.toFixed(2)}</span>
            <span class="seg-stat-lbl">Fare</span>
          </div>
          <div class="seg-stat-item">
            <span class="seg-stat-val">${seg.emissions_g}g</span>
            <span class="seg-stat-lbl">CO₂</span>
          </div>
        </div>
      </div>
    `;
  }).join("");
}

function renderComparisonMatrix(comparisons) {
  if (!criteriaMatrixGrid) return;

  const criteriaKeys = [
    { key: "time", label: "Fastest", sub: "Min Travel Time", iconSvg: ICONS.speed },
    { key: "fare", label: "Cheapest", sub: "Min Fare Cost", iconSvg: ICONS.fare },
    { key: "distance", label: "Shortest", sub: "Min Distance", iconSvg: ICONS.distance },
    { key: "co2", label: "Eco-Choice", sub: "Min CO2 Emissions", iconSvg: ICONS.leaf }
  ];

  if (!comparisons) {
    criteriaMatrixGrid.innerHTML = `
      <div class="matrix-placeholder">Select origin & destination to view routing criteria tradeoffs.</div>
    `;
    return;
  }

  criteriaMatrixGrid.innerHTML = criteriaKeys.map(c => {
    const item = comparisons[c.key];
    const j = item?.journey;
    const isSelected = state.criteria === c.key;

    // Primary highlighted metric for this criterion
    let primaryStat = "--";
    let subStats = [];
    if (j) {
      if (c.key === "time") {
        primaryStat = `${j.total_time_mins}m`;
        subStats = [`₹${j.total_fare.toFixed(0)}`, `${j.total_co2_grams}g`];
      } else if (c.key === "fare") {
        primaryStat = `₹${j.total_fare.toFixed(0)}`;
        subStats = [`${j.total_time_mins}m`, `${j.total_co2_grams}g`];
      } else if (c.key === "distance") {
        primaryStat = `${j.total_distance_km}km`;
        subStats = [`${j.total_time_mins}m`, `₹${j.total_fare.toFixed(0)}`, `${j.total_co2_grams}g`];
      } else if (c.key === "co2") {
        primaryStat = `${j.total_co2_grams}g`;
        subStats = [`${j.total_time_mins}m`, `₹${j.total_fare.toFixed(0)}`];
      }
    }

    return `
      <div class="matrix-card ${isSelected ? 'selected' : ''}" data-criteria="${c.key}">
        <div class="matrix-head">
          <span class="matrix-badge">${c.iconSvg} <span>${c.label}</span></span>
          ${isSelected ? '<span class="matrix-best-tag">ACTIVE</span>' : ''}
        </div>
        <div class="matrix-stat">${primaryStat}</div>
        <div class="matrix-sub">${subStats.length ? subStats.join(' • ') : c.sub}</div>
      </div>
    `;
  }).join("");

  criteriaMatrixGrid.querySelectorAll(".matrix-card").forEach(card => {
    card.addEventListener("click", () => {
      const crit = card.getAttribute("data-criteria");
      if (crit && crit !== state.criteria) setCriteria(crit);
    });
  });
}

function renderSdgReport(sdg, journey) {
  if (!sdg || !sdgContainer) return;
  const carCo2 = sdg.car_emissions_g;
  const transitCo2 = sdg.journey_emissions_g;
  const maxCo2 = Math.max(carCo2, transitCo2, 1);
  const carBarPct = 100;
  const transitBarPct = Math.min(100, Math.max(5, (transitCo2 / maxCo2) * 100));

  sdgContainer.innerHTML = `
    <div class="sdg-hero-card">
      <div class="sdg-header-row">
        <span class="sdg-title">${ICONS.leaf} UN SDG 13: Climate Action</span>
        <span class="reduction-pill">-${sdg.saving_pct}% CO₂ Emissions</span>
      </div>

      <div class="sdg-comparison-bars">
        <div class="bar-row">
          <div class="bar-meta">
            <span class="bar-label">${ICONS.car} Solo Private Car Baseline</span>
            <span class="bar-val">${carCo2}g CO₂</span>
          </div>
          <div class="bar-track">
            <div class="bar-fill car" style="width: ${carBarPct}%"></div>
          </div>
        </div>

        <div class="bar-row">
          <div class="bar-meta">
            <span class="bar-label">${ICONS.metro} Optimized Public Transit</span>
            <span class="bar-val">${transitCo2}g CO₂</span>
          </div>
          <div class="bar-track">
            <div class="bar-fill transit" style="width: ${transitBarPct}%"></div>
          </div>
        </div>
      </div>
    </div>

    <div class="tangible-grid">
      <div class="tangible-card">
        <span class="tangible-icon-svg">${ICONS.tree}</span>
        <div class="tangible-info">
          <span class="tangible-val">${sdg.tangible_metrics.trees_absorbed_days} Days</span>
          <span class="tangible-lbl">Mature Tree Carbon Absorption</span>
        </div>
      </div>

      <div class="tangible-card">
        <span class="tangible-icon-svg">${ICONS.battery}</span>
        <div class="tangible-info">
          <span class="tangible-val">${sdg.tangible_metrics.smartphones_charged}</span>
          <span class="tangible-lbl">Smartphone Charges Saved</span>
        </div>
      </div>
    </div>

    <div class="tangible-card" style="border-color: rgba(245, 158, 11, 0.3); background: rgba(245, 158, 11, 0.06);">
      <span class="tangible-icon-svg">${ICONS.city}</span>
      <div class="tangible-info">
        <span class="tangible-val" style="color: #fbbf24">SDG 11.2 Transit Access</span>
        <span class="tangible-lbl">Accessible Fare: ₹${journey.total_fare.toFixed(2)} (${sdg.sdg_11.affordability_score} Affordability)</span>
      </div>
    </div>
  `;
}

// ==========================================================================
// Animation Loop & Canvas Rendering
// ==========================================================================
function startAnimationLoop() {
  function loop(time) {
    state.pulseProgress = (state.pulseProgress + 0.006) % 1;

    // Path wave animation
    if (state.pathWaveActive) {
      const elapsed = time - state.waveStartTime;
      const duration = 1200; // ms
      state.pathWaveProgress = Math.min(1, elapsed / duration);
      if (state.pathWaveProgress >= 1) {
        state.pathWaveActive = false;
      }
    }

    drawNetwork();
    requestAnimationFrame(loop);
  }
  requestAnimationFrame(loop);
}

function zoomCanvas(factor) {
  state.scale = Math.max(0.4, Math.min(3.0, state.scale * factor));
  hideNodeContext();
  hideQuickConnect();
}

function fitCanvasView() {
  if (state.stops.length === 0) return;
  const xs = state.stops.map(s => s.x);
  const ys = state.stops.map(s => s.y);
  const minX = Math.min(...xs);
  const maxX = Math.max(...xs);
  const minY = Math.min(...ys);
  const maxY = Math.max(...ys);

  const rect = canvasContainer.getBoundingClientRect();
  const netW = (maxX - minX) + 200;
  const netH = (maxY - minY) + 200;

  const scaleX = rect.width / netW;
  const scaleY = rect.height / netH;
  state.scale = Math.max(0.6, Math.min(1.4, Math.min(scaleX, scaleY)));

  state.panX = (rect.width - (minX + maxX) * state.scale) / 2;
  state.panY = (rect.height - (minY + maxY) * state.scale) / 2;

  hideNodeContext();
  hideQuickConnect();
}

function screenToWorld(sx, sy) {
  return {
    x: (sx - state.panX) / state.scale,
    y: (sy - state.panY) / state.scale
  };
}

function worldToScreen(wx, wy) {
  return {
    x: wx * state.scale + state.panX,
    y: wy * state.scale + state.panY
  };
}

// ==========================================================================
// Canvas Drawing: Clean Multi-Modal Tracks & Zero Emojis
// ==========================================================================
function drawNetwork() {
  const rect = canvasContainer.getBoundingClientRect();
  ctx.clearRect(0, 0, rect.width, rect.height);

  ctx.save();
  ctx.translate(state.panX, state.panY);
  ctx.scale(state.scale, state.scale);

  // 1. Warm Minimalist Dot Grid
  drawWarmGrid();

  // 2. Identify active segments in the chosen journey
  const activeSegmentsMap = new Map();
  if (state.activeJourney && state.activeJourney.segments) {
    state.activeJourney.segments.forEach((seg, idx) => {
      const pairKey = [seg.origin_id, seg.destination_id].sort().join("-");
      activeSegmentsMap.set(pairKey, { seg, idx });
    });
  }

  // 3. Draw Unique Connections
  const drawnPairs = new Set();
  state.connections.forEach(conn => {
    const pairKey = [conn.from_id, conn.to_id].sort().join("-");
    if (drawnPairs.has(pairKey)) return;
    drawnPairs.add(pairKey);

    const fromNode = state.stops.find(s => s.id === conn.from_id);
    const toNode = state.stops.find(s => s.id === conn.to_id);
    if (!fromNode || !toNode) return;

    const meta = MODE_META[conn.vehicle.type] || MODE_META["default"];
    const activeInfo = activeSegmentsMap.get(pairKey);
    const isRouteActive = Boolean(activeInfo);

    drawSingleTrack(fromNode, toNode, conn, meta, isRouteActive, activeInfo);
  });

  // 4. Rubberband Link
  if (state.isDrawingLink && state.linkingSourceNode) {
    drawRubberbandLaser(state.linkingSourceNode, state.rubberbandEndPos);
  }

  // 5. Kinetic Vehicles Flowing Along Optimal Path
  if (state.activeJourney && state.activeJourney.segments) {
    drawAnimatedVehicles(state.activeJourney.segments);
  }

  // 6. Draw Stations (Nodes)
  state.stops.forEach(stop => {
    drawStationNode(stop);
  });

  ctx.restore();
}

function drawWarmGrid() {
  ctx.fillStyle = "rgba(245, 235, 220, 0.04)";
  const spacing = 44;
  for (let x = 0; x < 1400; x += spacing) {
    for (let y = 0; y < 900; y += spacing) {
      ctx.fillRect(x, y, 1.6, 1.6);
    }
  }
}

function drawSingleTrack(fromNode, toNode, conn, meta, isRouteActive, activeInfo) {
  const x1 = fromNode.x;
  const y1 = fromNode.y;
  const x2 = toNode.x;
  const y2 = toNode.y;

  ctx.save();

  if (isRouteActive) {
    let alphaMultiplier = 1;
    if (state.pathWaveActive && activeInfo) {
      const totalSegs = state.activeJourney.segments.length;
      const segRatio = activeInfo.idx / totalSegs;
      alphaMultiplier = (state.pathWaveProgress < segRatio) ? 0.25 : 1;
    }

    // Outer Radiant Track
    ctx.beginPath();
    ctx.moveTo(x1, y1);
    ctx.lineTo(x2, y2);
    ctx.lineWidth = 5.5;
    ctx.strokeStyle = meta.color;
    ctx.shadowColor = meta.colorBright;
    ctx.shadowBlur = 18;
    ctx.globalAlpha = 0.95 * alphaMultiplier;
    ctx.stroke();

    // Inner Core Electric Pulse
    ctx.beginPath();
    ctx.moveTo(x1, y1);
    ctx.lineTo(x2, y2);
    ctx.lineWidth = 2.2;
    ctx.strokeStyle = "#ffffff";
    ctx.shadowBlur = 0;
    ctx.setLineDash([14, 8]);
    ctx.lineDashOffset = -(Date.now() / 25) % 22;
    ctx.stroke();
    ctx.setLineDash([]);
  } else {
    // Inactive Base Track
    ctx.shadowBlur = 0;
    ctx.globalAlpha = 0.35;
    ctx.beginPath();
    ctx.moveTo(x1, y1);
    ctx.lineTo(x2, y2);
    ctx.lineWidth = 2.2;
    ctx.strokeStyle = meta.color;
    ctx.stroke();
  }
  ctx.restore();

  // Route Midpoint Badge (clean textual tag, no emojis)
  drawLaneMidpointBadge(x1, y1, x2, y2, conn, meta, isRouteActive);
}

function drawLaneMidpointBadge(x1, y1, x2, y2, conn, meta, isRouteActive) {
  const mx = (x1 + x2) / 2;
  const my = (y1 + y2) / 2;

  const isHovered = state.hoveredConnection &&
    (([conn.from_id, conn.to_id].sort().join("-")) ===
     ([state.hoveredConnection.from_id, state.hoveredConnection.to_id].sort().join("-")));

  ctx.save();
  ctx.font = "600 9px 'JetBrains Mono', monospace";
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";

  const badgeText = isHovered ? "Delete Link" : `${conn.distance_km}km [${meta.typeCode}]`;
  const textWidth = ctx.measureText(badgeText).width;

  // Background capsule
  ctx.beginPath();
  ctx.roundRect(mx - textWidth / 2 - 8, my - 9, textWidth + 16, 18, 5);
  ctx.fillStyle = isHovered ? "#b91c1c" : (isRouteActive ? "rgba(22, 20, 18, 0.96)" : "rgba(18, 16, 14, 0.88)");
  ctx.strokeStyle = isHovered ? "#ef4444" : (isRouteActive ? meta.colorBright : "rgba(245, 235, 220, 0.14)");
  ctx.lineWidth = 1;
  ctx.fill();
  ctx.stroke();

  // Text
  ctx.fillStyle = isHovered ? "#ffffff" : (isRouteActive ? "#ffffff" : "rgba(245, 235, 220, 0.75)");
  ctx.fillText(badgeText, mx, my);
  ctx.restore();
}

function drawAnimatedVehicles(segments) {
  segments.forEach((seg, i) => {
    const fromNode = state.stops.find(s => s.id === seg.origin_id);
    const toNode = state.stops.find(s => s.id === seg.destination_id);
    if (!fromNode || !toNode) return;

    const meta = MODE_META[seg.vehicle.type] || MODE_META["default"];
    const x1 = fromNode.x;
    const y1 = fromNode.y;
    const x2 = toNode.x;
    const y2 = toNode.y;

    const progress = (state.pulseProgress + (i * 0.35)) % 1;
    const px = x1 + (x2 - x1) * progress;
    const py = y1 + (y2 - y1) * progress;
    const angle = Math.atan2(y2 - y1, x2 - x1);

    ctx.save();
    ctx.translate(px, py);
    ctx.rotate(angle);

    // Subtle Halo
    ctx.beginPath();
    ctx.arc(0, 0, 8, 0, Math.PI * 2);
    ctx.fillStyle = meta.color;
    ctx.shadowColor = meta.colorBright;
    ctx.shadowBlur = 16;
    ctx.fill();

    // Clean Arrow Vector
    ctx.beginPath();
    ctx.moveTo(7, 0);
    ctx.lineTo(-5, -4);
    ctx.lineTo(-3, 0);
    ctx.lineTo(-5, 4);
    ctx.closePath();
    ctx.fillStyle = "#ffffff";
    ctx.shadowBlur = 0;
    ctx.fill();

    ctx.restore();
  });
}

function drawStationNode(stop) {
  const isOrigin = stop.id === state.originId;
  const isDest = stop.id === state.destId;
  const isSelected = state.selectedNode && state.selectedNode.id === stop.id;
  const isHovered = state.hoveredNode && state.hoveredNode.id === stop.id;
  const isPartOfActiveRoute = state.activeJourney && state.activeJourney.segments &&
    state.activeJourney.segments.some(s => s.origin_id === stop.id || s.destination_id === stop.id);

  ctx.save();

  // 1. Origin Golden Sun Radiance Aura
  if (isOrigin) {
    const pulse1 = (Date.now() / 800) % 1;
    const rad1 = 18 + pulse1 * 22;
    ctx.beginPath();
    ctx.arc(stop.x, stop.y, rad1, 0, Math.PI * 2);
    ctx.strokeStyle = `rgba(245, 158, 11, ${1 - pulse1})`;
    ctx.lineWidth = 2;
    ctx.stroke();
  }

  // 2. Destination Rose Target Ring
  if (isDest) {
    const pulse2 = (Date.now() / 900) % 1;
    const rad2 = 18 + pulse2 * 22;
    ctx.beginPath();
    ctx.arc(stop.x, stop.y, rad2, 0, Math.PI * 2);
    ctx.strokeStyle = `rgba(244, 63, 94, ${1 - pulse2})`;
    ctx.lineWidth = 2;
    ctx.stroke();
  }

  // 3. Station Shell
  const radius = (isHovered || isSelected) ? 22 : 17;
  ctx.beginPath();
  ctx.arc(stop.x, stop.y, radius, 0, Math.PI * 2);

  if (isOrigin) {
    ctx.fillStyle = "#f59e0b";
    ctx.shadowColor = "#f59e0b";
    ctx.shadowBlur = 24;
  } else if (isDest) {
    ctx.fillStyle = "#f43f5e";
    ctx.shadowColor = "#f43f5e";
    ctx.shadowBlur = 24;
  } else if (isPartOfActiveRoute) {
    ctx.fillStyle = "#14b8a6";
    ctx.shadowColor = "#14b8a6";
    ctx.shadowBlur = 16;
  } else {
    ctx.fillStyle = "#262320";
    ctx.shadowColor = "rgba(0, 0, 0, 0.7)";
    ctx.shadowBlur = 8;
  }
  ctx.fill();

  // Inner Core
  ctx.beginPath();
  ctx.arc(stop.x, stop.y, (isHovered || isSelected) ? 12 : 9, 0, Math.PI * 2);
  ctx.fillStyle = (isOrigin || isDest || isPartOfActiveRoute) ? "#ffffff" : "#141312";
  ctx.shadowBlur = 0;
  ctx.fill();

  // Connector handle ring on hover/select
  if (isHovered || isSelected) {
    ctx.beginPath();
    ctx.arc(stop.x, stop.y, radius + 5, 0, Math.PI * 2);
    ctx.strokeStyle = "rgba(245, 158, 11, 0.6)";
    ctx.lineWidth = 1.5;
    ctx.setLineDash([4, 4]);
    ctx.stroke();
    ctx.setLineDash([]);
  }

  // Station Label
  ctx.font = isHovered ? "bold 13px 'Plus Jakarta Sans', sans-serif" : "600 12px 'Plus Jakarta Sans', sans-serif";
  ctx.fillStyle = isOrigin ? "#fbbf24" : (isDest ? "#fb7185" : (isPartOfActiveRoute ? "#2dd4bf" : "#faf8f5"));
  ctx.textAlign = "center";
  ctx.fillText(`${stop.name}`, stop.x, stop.y + 36);

  // Station ID Tag
  ctx.font = "bold 9px 'JetBrains Mono', monospace";
  ctx.fillStyle = isOrigin ? "#d97706" : (isDest ? "#e11d48" : "#8c8376");
  ctx.fillText(`[${stop.id}]`, stop.x, stop.y + 48);

  ctx.restore();
}

function drawRubberbandLaser(sourceNode, mousePos) {
  ctx.save();
  ctx.beginPath();
  ctx.moveTo(sourceNode.x, sourceNode.y);
  ctx.lineTo(mousePos.x, mousePos.y);
  ctx.lineWidth = 3;
  ctx.strokeStyle = "#f59e0b";
  ctx.shadowColor = "#f59e0b";
  ctx.shadowBlur = 18;
  ctx.setLineDash([8, 4]);
  ctx.lineDashOffset = -(Date.now() / 20) % 12;
  ctx.stroke();
  ctx.setLineDash([]);

  const p = (Date.now() / 600) % 1;
  const lx = sourceNode.x + (mousePos.x - sourceNode.x) * p;
  const ly = sourceNode.y + (mousePos.y - sourceNode.y) * p;
  ctx.beginPath();
  ctx.arc(lx, ly, 5, 0, Math.PI * 2);
  ctx.fillStyle = "#ffffff";
  ctx.fill();

  ctx.restore();
}

// ==========================================================================
// User Interactions: Drag & Drop, Linking, Deletion, Popovers
// ==========================================================================
function initEventListeners() {
  selectOrigin.addEventListener("change", (e) => {
    state.originId = e.target.value;
    runRouteSearch();
  });

  selectDest.addEventListener("change", (e) => {
    state.destId = e.target.value;
    runRouteSearch();
  });

  btnSwapStops.addEventListener("click", () => {
    const temp = state.originId;
    state.originId = state.destId;
    state.destId = temp;
    selectOrigin.value = state.originId;
    selectDest.value = state.destId;
    runRouteSearch();
  });

  if (routeForm) {
    routeForm.addEventListener("submit", (e) => {
      e.preventDefault();
      runRouteSearch();
    });
  }

  document.querySelectorAll(".preset-btn").forEach(btn => {
    btn.addEventListener("click", () => {
      const orig = btn.getAttribute("data-origin");
      const dest = btn.getAttribute("data-dest");
      if (orig && dest) {
        state.originId = orig;
        state.destId = dest;
        selectOrigin.value = orig;
        selectDest.value = dest;
        runRouteSearch();
      }
    });
  });

  document.getElementById("btnZoomIn").addEventListener("click", () => zoomCanvas(1.2));
  document.getElementById("btnZoomOut").addEventListener("click", () => zoomCanvas(0.8));
  document.getElementById("btnFitMap").addEventListener("click", fitCanvasView);

  setupModals();
  document.getElementById("btnResetNetwork").addEventListener("click", resetNetwork);

  setupCanvasInteractions();
  setupNodeContextMenuActions();
}

function setCriteria(crit) {
  state.criteria = crit;
  document.querySelectorAll(".matrix-card").forEach(c => {
    const isSelected = c.getAttribute("data-criteria") === crit;
    c.classList.toggle("selected", isSelected);
    const bestTag = c.querySelector(".matrix-best-tag");
    if (isSelected && !bestTag) {
      const head = c.querySelector(".matrix-head");
      if (head) {
        const tag = document.createElement("span");
        tag.className = "matrix-best-tag";
        tag.textContent = "ACTIVE";
        head.appendChild(tag);
      }
    } else if (!isSelected && bestTag) {
      bestTag.remove();
    }
  });
  runRouteSearch();
}

function setupNodeContextMenuActions() {
  btnCtxConnect.addEventListener("click", () => {
    if (!state.selectedNode) return;
    state.isDrawingLink = true;
    state.linkingSourceNode = state.selectedNode;
    state.rubberbandEndPos = { x: state.selectedNode.x, y: state.selectedNode.y };
    hideNodeContext();
    showToast(`Click target station to connect from ${state.linkingSourceNode.name}`, "info");
  });

  btnCtxOrigin.addEventListener("click", () => {
    if (!state.selectedNode) return;
    state.originId = state.selectedNode.id;
    selectOrigin.value = state.originId;
    hideNodeContext();
    runRouteSearch();
  });

  btnCtxDest.addEventListener("click", () => {
    if (!state.selectedNode) return;
    state.destId = state.selectedNode.id;
    selectDest.value = state.destId;
    hideNodeContext();
    runRouteSearch();
  });

  btnCtxDelete.addEventListener("click", async () => {
    if (!state.selectedNode) return;
    const target = state.selectedNode;
    hideNodeContext();
    if (!confirm(`Delete station "${target.name}" [${target.id}] and all connected links?`)) return;

    try {
      const res = await fetch("/api/stops/delete", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ id: target.id })
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.error || "Failed to delete station");

      showToast(`Station ${target.name} deleted`, "info");
      await fetchNetworkData();
      if (state.originId === target.id) state.originId = state.stops[0]?.id || "";
      if (state.destId === target.id) state.destId = state.stops[1]?.id || "";
      runRouteSearch();
    } catch (err) {
      showToast(err.message, "error");
    }
  });

  qcBtnCancel.addEventListener("click", () => {
    hideQuickConnect();
    pendingConnection = null;
  });

  qcBtnConfirm.addEventListener("click", async () => {
    if (!pendingConnection) return;
    const distance_km = parseFloat(qcDistance.value) || 5.0;
    const vehicle_id = qcVehicle.value;

    try {
      const res = await fetch("/api/connections", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          from_id: pendingConnection.from.id,
          to_id: pendingConnection.to.id,
          distance_km,
          vehicle_id,
          bidirectional: true
        })
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.error || "Failed to create connection");

      showToast(`New route established between ${pendingConnection.from.name} and ${pendingConnection.to.name}!`, "success");
      hideQuickConnect();
      pendingConnection = null;
      await fetchNetworkData();
      runRouteSearch();
    } catch (err) {
      showToast(err.message, "error");
    }
  });
}

function showNodeContext(node) {
  state.selectedNode = node;
  const screenPos = worldToScreen(node.x, node.y);
  nodeContextBar.style.left = `${screenPos.x}px`;
  nodeContextBar.style.top = `${screenPos.y - 10}px`;
  nodeContextBar.style.display = "flex";
}

function hideNodeContext() {
  nodeContextBar.style.display = "none";
  state.selectedNode = null;
}

function showQuickConnect(fromNode, toNode) {
  pendingConnection = { from: fromNode, to: toNode };
  const midX = (fromNode.x + toNode.x) / 2;
  const midY = (fromNode.y + toNode.y) / 2;
  const screenPos = worldToScreen(midX, midY);

  qcTitle.textContent = `Connect: ${fromNode.name} to ${toNode.name}`;
  const distPixels = Math.hypot(toNode.x - fromNode.x, toNode.y - fromNode.y);
  const estimatedKm = Math.max(1, Math.round(distPixels * 0.035 * 10) / 10);
  qcDistance.value = estimatedKm;

  quickConnectPopover.style.left = `${screenPos.x}px`;
  quickConnectPopover.style.top = `${screenPos.y}px`;
  quickConnectPopover.style.display = "block";
}

function hideQuickConnect() {
  quickConnectPopover.style.display = "none";
}

function setupCanvasInteractions() {
  canvas.addEventListener("mousedown", (e) => {
    const rect = canvas.getBoundingClientRect();
    const mouseX = e.clientX - rect.left;
    const mouseY = e.clientY - rect.top;
    const worldPos = screenToWorld(mouseX, mouseY);

    if (state.isDrawingLink) {
      const targetNode = findNodeAt(worldPos.x, worldPos.y);
      if (targetNode && targetNode.id !== state.linkingSourceNode.id) {
        showQuickConnect(state.linkingSourceNode, targetNode);
      }
      state.isDrawingLink = false;
      state.linkingSourceNode = null;
      return;
    }

    if (state.hoveredConnection) {
      deleteConnection(state.hoveredConnection);
      return;
    }

    const clickedNode = findNodeAt(worldPos.x, worldPos.y);
    if (clickedNode) {
      state.draggingNode = clickedNode;
      state.hasDragged = false;
      showNodeContext(clickedNode);
    } else {
      hideNodeContext();
      hideQuickConnect();
      state.isPanning = true;
      state.startPan = { x: mouseX - state.panX, y: mouseY - state.panY };
    }
  });


  window.addEventListener("mousemove", (e) => {
    const rect = canvas.getBoundingClientRect();
    const mouseX = e.clientX - rect.left;
    const mouseY = e.clientY - rect.top;
    const worldPos = screenToWorld(mouseX, mouseY);

    if (state.isDrawingLink) {
      state.rubberbandEndPos = worldPos;
      return;
    }

    if (state.draggingNode) {
      state.draggingNode.x = worldPos.x;
      state.draggingNode.y = worldPos.y;
      state.hasDragged = true;
      hideNodeContext();
      canvas.style.cursor = "grabbing";
      return;
    }

    if (state.isPanning) {
      state.panX = mouseX - state.startPan.x;
      state.panY = mouseY - state.startPan.y;
      canvas.style.cursor = "grabbing";
      return;
    }

    const hovered = findNodeAt(worldPos.x, worldPos.y);
    state.hoveredNode = hovered;
    state.hoveredConnection = hovered ? null : findConnectionAt(worldPos.x, worldPos.y);

    if (state.hoveredConnection) {
      canvas.style.cursor = "pointer";
    } else if (hovered) {
      canvas.style.cursor = "grab";
    } else {
      canvas.style.cursor = "default";
    }

    if (hovered) {
      tooltip.style.opacity = "1";
      tooltip.style.left = `${mouseX}px`;
      tooltip.style.top = `${mouseY}px`;
      tooltip.innerHTML = `
        <strong>${hovered.name}</strong> [${hovered.id}]<br>
        <span style="color: #d4cec4; font-size: 0.72rem;">Click for actions: Connect, Set Origin, Delete • Drag to move</span>
      `;
    } else {
      tooltip.style.opacity = "0";
    }
  });

  window.addEventListener("mouseup", async () => {
    if (state.draggingNode) {
      if (state.hasDragged) {
        try {
          await fetch("/api/stops/update_coords", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
              id: state.draggingNode.id,
              x: state.draggingNode.x,
              y: state.draggingNode.y
            })
          });
        } catch (e) {
          console.warn("Could not save coordinate:", e);
        }
      }
      state.draggingNode = null;
    }
    state.isPanning = false;
  });

  canvas.addEventListener("wheel", (e) => {
    e.preventDefault();
    const zoomFactor = e.deltaY < 0 ? 1.1 : 0.9;
    zoomCanvas(zoomFactor);
  });
}

function findNodeAt(x, y) {
  const radius = 24;
  for (const s of state.stops) {
    const dx = s.x - x;
    const dy = s.y - y;
    if (dx * dx + dy * dy <= radius * radius) {
      return s;
    }
  }
  return null;
}

function findConnectionAt(x, y) {
  const hitDist = 20;
  const testedPairs = new Set();
  for (const conn of state.connections) {
    const pairKey = [conn.from_id, conn.to_id].sort().join("-");
    if (testedPairs.has(pairKey)) continue;
    testedPairs.add(pairKey);

    const fromNode = state.stops.find(s => s.id === conn.from_id);
    const toNode = state.stops.find(s => s.id === conn.to_id);
    if (!fromNode || !toNode) continue;

    const mx = (fromNode.x + toNode.x) / 2;
    const my = (fromNode.y + toNode.y) / 2;

    if (Math.hypot(x - mx, y - my) <= hitDist) {
      return conn;
    }
  }
  return null;
}

async function deleteConnection(conn) {
  if (!confirm(`Delete ${conn.vehicle.name} route link between ${conn.from_name} and ${conn.to_name}?`)) return;

  try {
    const res = await fetch("/api/connections/delete", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        from_id: conn.from_id,
        to_id: conn.to_id,
        vehicle_id: conn.vehicle.id,
        bidirectional: true
      })
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "Failed to remove route");

    showToast("Route link removed successfully", "info");
    await fetchNetworkData();
    runRouteSearch();
  } catch (err) {
    showToast(err.message, "error");
  }
}

// ==========================================================================
// Modal Forms & Reset
// ==========================================================================
function setupModals() {
  const btnConn = document.getElementById("btnAddConnection");
  if (btnConn) {
    btnConn.addEventListener("click", () => {
      document.getElementById("modalAddConnection").classList.add("active");
    });
  }

  document.querySelectorAll(".modal-close, [data-modal]").forEach(elem => {
    elem.addEventListener("click", () => {
      const modalId = elem.getAttribute("data-modal");
      if (modalId) document.getElementById(modalId)?.classList.remove("active");
    });
  });

  document.getElementById("formAddConnection").addEventListener("submit", async (e) => {
    e.preventDefault();
    const from_id = document.getElementById("connOrigin").value;
    const to_id = document.getElementById("connDest").value;
    const distance_km = parseFloat(document.getElementById("connDist").value);
    const vehicle_id = document.getElementById("connVehicle").value;
    const bidirectional = document.getElementById("connBidi").checked;

    if (from_id === to_id) {
      showToast("Origin and destination must be distinct", "error");
      return;
    }

    try {
      const res = await fetch("/api/connections", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ from_id, to_id, distance_km, vehicle_id, bidirectional })
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.error || "Failed to add connection");

      document.getElementById("modalAddConnection").classList.remove("active");
      document.getElementById("formAddConnection").reset();
      showToast("Transit route established!", "success");
      await fetchNetworkData();
      runRouteSearch();
    } catch (err) {
      showToast(err.message, "error");
    }
  });
}

async function resetNetwork() {
  if (!confirm("Reset transit network back to default prototype configuration?")) return;
  try {
    const res = await fetch("/api/reset", { method: "POST" });
    if (res.ok) {
      showToast("Network restored to default prototype", "info");
      state.originId = "S1";
      state.destId = "S6";
      state.criteria = "time";
      hideNodeContext();
      hideQuickConnect();
      await fetchNetworkData();
      runRouteSearch(true);
    }
  } catch (e) {
    showToast("Error resetting network: " + e.message, "error");
  }
}

// ==========================================================================
// Toast Notifications
// ==========================================================================
function showToast(message, type = "info") {
  const container = document.getElementById("toastContainer");
  if (!container) return;

  const toast = document.createElement("div");
  toast.className = `toast ${type}`;

  const iconMap = {
    success: ICONS.check,
    error: ICONS.close,
    info: ICONS.info
  };

  toast.innerHTML = `<span class="toast-icon-wrap">${iconMap[type] || ICONS.info}</span> <span>${message}</span>`;
  container.appendChild(toast);

  setTimeout(() => {
    toast.style.opacity = "0";
    toast.style.transform = "translateY(10px)";
    setTimeout(() => toast.remove(), 300);
  }, 3500);
}

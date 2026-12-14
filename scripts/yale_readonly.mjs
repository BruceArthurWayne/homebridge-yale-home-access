#!/usr/bin/env node

/**
 * Read-only Yale Home discovery through an existing Home Assistant integration.
 * This client uses only GET requests to Home Assistant's REST API.
 */

const baseUrl = process.env.HA_URL?.replace(/\/+$/, "");
const token = process.env.HA_TOKEN;
const historyDays = Math.min(Math.max(Number(process.env.HA_HISTORY_DAYS || 7), 1), 30);

if (!baseUrl || !token) {
  console.error("Set HA_URL and HA_TOKEN in the environment. No values are saved by this script.");
  process.exit(2);
}

const sensitiveEntity = /pin|passcode|access.?code|credential.?value/i;
const relevantName = /yale|lock|door|keypad|operator|operation/i;
const operationFields = ["operation_method", "method", "remote", "keypad", "manual", "tag", "autorelock"];
const diagnosticFields = ["device_class", "unit_of_measurement", ...operationFields];

async function getJson(path) {
  const response = await fetch(`${baseUrl}${path}`, {
    method: "GET",
    headers: { Authorization: `Bearer ${token}`, Accept: "application/json" },
    signal: AbortSignal.timeout(20000),
  });
  if (!response.ok) {
    throw new Error(`Home Assistant GET returned HTTP ${response.status} for ${path.split("?")[0]}`);
  }
  return response.json();
}

function safeState(value) {
  const text = String(value ?? "");
  return /^\d{4,8}$/.test(text) ? "[MASKED]" : text;
}

function safeAttributes(attributes = {}) {
  const safe = {};
  for (const key of diagnosticFields) {
    if (Object.hasOwn(attributes, key)) safe[key] = attributes[key];
  }
  return safe;
}

function isYaleRelated(entity) {
  const id = String(entity.entity_id || "");
  if (sensitiveEntity.test(id)) return false;
  const domain = id.split(".")[0];
  const name = String(entity.attributes?.friendly_name || "");
  if (domain === "lock") return true;
  return ["sensor", "binary_sensor", "button"].includes(domain) &&
    relevantName.test(`${id} ${name}`);
}

function summarize(entity) {
  return {
    entity_id: entity.entity_id,
    name: entity.attributes?.friendly_name || entity.entity_id,
    state: safeState(entity.state),
    last_changed: entity.last_changed,
    attributes: safeAttributes(entity.attributes),
  };
}

try {
  const states = await getJson("/api/states");
  const entities = states.filter(isYaleRelated).map(summarize);
  const historyTargets = states.filter((entity) => {
    const id = String(entity.entity_id || "");
    const domain = id.split(".")[0];
    return !sensitiveEntity.test(id) &&
      (domain === "lock" || /operator|operation/i.test(`${id} ${entity.attributes?.friendly_name || ""}`));
  });

  let history = { available: false, reason: "No lock or operator entities found.", events: [] };
  if (historyTargets.length) {
    const since = new Date(Date.now() - historyDays * 86400000).toISOString();
    const query = new URLSearchParams({ filter_entity_id: historyTargets.map((e) => e.entity_id).join(",") });
    try {
      const result = await getJson(`/api/history/period/${encodeURIComponent(since)}?${query}`);
      const events = result.flatMap((group) => group).map((event) => ({
        entity_id: event.entity_id,
        state: safeState(event.state),
        last_changed: event.last_changed,
        attributes: safeAttributes(event.attributes),
      })).sort((a, b) => String(b.last_changed).localeCompare(String(a.last_changed)));
      history = { available: true, days_requested: historyDays, event_count: events.length, events: events.slice(0, 250) };
    } catch (error) {
      history = { available: false, reason: error.message, events: [] };
    }
  }

  const result = {
    mode: "read-only via existing Home Assistant Yale integration",
    generated_at: new Date().toISOString(),
    request_methods: ["GET"],
    discovered_entity_count: entities.length,
    entities,
    access_code_metadata: {
      available: false,
      note: "The Home Assistant Yale integration does not expose an access-code list or PIN values through its standard entities. This reader makes no credential API calls.",
    },
    activity_history: history,
  };
  console.log(JSON.stringify(result, null, 2));
} catch (error) {
  console.error(`Read-only discovery failed: ${error.message}`);
  process.exitCode = 1;
}

---
type: brief
title: Janus Digital ready — vendor compatibility technical sheet
slug: janus-digital-ready-vendor-compatibility-oct-2026
created: 2026-10-21
updated: 2026-10-24
audience: department
departments: ["office-of-ceo", "engineering", "marketing"]
status: active
captured_by: bonaventure-wong
confidence: medium
sources: ["smart-building-brands-protocols-and-integration-methods", "how-janus-build-digital-twin"]
related: ["how-janus-build-digital-twin", "platform-claims-discipline"]
swept: true
swept_to: sources\articles\janus-digital-ready-vendor-compatibility-technical-sheet-2.md
---
# Janus Digital ready: systems Janus already unifies into its platform

**Janus Digital · Technical sheet · October 2026** — Hardware agnostic · No rip-and-replace

Janus Digital connects to a building's existing BMS, plant, lifts, sensors and meters over the open protocols they already speak, then builds the live digital twin on top. No new controllers, no replacement of the incumbent BMS. The brands below connect through a native protocol, a gateway or a vendor API.

| 8 | 200+ | <1 s |
|---|---|---|
| Native protocols | Brands covered | Collection to twin |

**Native protocols:** BACnet IP / MS/TP / SC · Modbus RTU / TCP · OPC UA · MQTT · oBIX · KNX · LoRa / LoRaWAN · NB-IoT

**Integration paths:** **Direct** — native protocol · **Gateway** — vendor gateway, M-Bus master or head-end · **API** — vendor cloud API · **Confirm** — interface varies by model, confirmed in survey

## BMS & Controls

| Brand | Path |
|---|---|
| Tridium | Direct |
| Honeywell | Direct |
| Siemens | Direct |
| Johnson Controls | Direct |
| Schneider Electric | Direct |
| ABB | Direct |
| Trane | Direct |
| Carrier | Direct |
| Automated Logic | Direct |
| Delta Controls | Direct |
| Distech Controls | Direct |
| KMC Controls | Direct |
| Alerton | Direct |
| Reliable Controls | Direct |
| Sauter | Direct |
| Priva | Direct |
| Loytec | Direct |
| Azbil | Confirm |

## HVAC Plant & Pumps

| Brand | Path |
|---|---|
| Danfoss | Direct |
| Belimo | Direct |
| Grundfos | Direct |
| Daikin | Gateway |
| Mitsubishi Electric | Confirm |

## Lifts & Escalators

| Brand | Path |
|---|---|
| Schindler | Direct |
| Otis | API |
| KONE | API |
| TK Elevator | API |

## IoT, IAQ & LoRaWAN Sensors

| Brand | Path |
|---|---|
| Kaiterra | Direct |
| Awair | Direct |
| uHoo | Direct |
| Vaisala | Direct |
| Airthings | Direct |
| Milesight | Direct |
| RAKwireless | Gateway |
| Dragino | Direct |
| Elsys | Direct |
| Netvox | Direct |
| Decentlab | Direct |
| EnOcean | Gateway |
| Disruptive Technologies | API |
| Aranet | Confirm |
| Sensirion | Confirm |

## Occupancy & People Counting

| Brand | Path |
|---|---|
| Butlr | API |
| Density | API |
| Xovis | API |
| Terabee | Confirm |

## Energy & Sub-Meters

| Brand | Path |
|---|---|
| Carlo Gavazzi | Direct |
| Accuenergy | Direct |
| Socomec | Direct |
| Eastron | Direct |

## Utility Meters

| Brand | Path |
|---|---|
| Kamstrup | Gateway |
| Landis+Gyr | Gateway |
| Diehl Metering | Confirm |
| Itron | Confirm |

## Integration Platforms

| Brand | Path |
|---|---|
| J2 Innovations | Direct |
| Ignition (IA) | Direct |
| Kepware (PTC) | Direct |

## How the 57 brands connect

| Count | Path | Meaning |
|---|---|---|
| 38 | Direct | Native BACnet, Modbus, OPC UA, MQTT, KNX or LoRaWAN |
| 5 | Gateway | Vendor gateway, M-Bus master or utility head-end |
| 7 | API | Lift and occupancy vendors' cloud APIs |
| 7 | Confirm | Interface varies by model; verified in the site survey |

*Janus Digital is the agentic AI platform that runs the world's real assets. © Janus Digital Global FZE, 2026*

## Open items before external use

- API path: the "How Janus build Digital Twin" deck lists eight protocols but not vendor cloud APIs — CTO to confirm before the seven API brands are shown as ready.
- 8 protocols, 200+ brands and <1 s come from that deck, not the 25-Aug claims sheet.
- Headline claim: "already unifies" asserts live deployments on these brands; the sheet evidences protocol compatibility only (7 brands still Confirm). Verify field deployments per brand, or soften to "systems Janus is built to unify".

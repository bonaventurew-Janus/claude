---
type: source
source_type: article
kind: article
title: Janus Digital ready — vendor compatibility technical sheet
source_url: 
authors: []
captured_at: "2026-10-21T13:04:49Z"
sensitivity: dept
sensitivity_confidence: 0.6
topics: []
related: []
swept_from: janus-digital-ready-vendor-compatibility-oct-2026.md
swept_at: "2026-10-21T13:04:49Z"
---

# Janus Digital ready: systems Janus already unifies into its platform

**Janus Digital · Technical sheet · October 2026** — Hardware agnostic · No rip-and-replace

Janus Digital connects to a building's existing BMS, plant, lifts, sensors and meters over the open protocols they already speak, then builds the live digital twin on top. No new controllers, no replacement of the incumbent BMS. The 57 brands below were checked against each vendor's own documentation in October 2026; 50 connect today through a native protocol, a gateway or a vendor API.

| 8 | 200+ | <1 s | 14 days |
|---|---|---|---|
| Native protocols | Brands covered | Collection to twin | To full deployment |

**Native protocols:** BACnet IP / MS/TP / SC · Modbus RTU / TCP · OPC UA · MQTT · oBIX · KNX · LoRa / LoRaWAN · NB-IoT

**Integration paths:** **Direct** — native protocol · **Gateway** — vendor gateway, M-Bus master or head-end · **API** — vendor cloud API · **Confirm** — interface varies by model, confirmed in survey

## BMS & Controls

| Brand | Product | Protocols / interface | Path |
|---|---|---|---|
| Tridium | Niagara 4 | BACnet, Modbus, MQTT, oBIX, OPC UA, KNX | Direct |
| Honeywell | EBI / Forge | BACnet incl. SC, OPC UA, LonWorks | Direct |
| Siemens | Desigo CC | BACnet, Modbus, KNX, OPC, Haystack | Direct |
| Johnson Controls | Metasys | BACnet, Modbus, KNX, MQTT, OPC UA | Direct |
| Schneider Electric | EcoStruxure BO | BACnet, Modbus, LonWorks | Direct |
| ABB | Cylon FLXeon | BACnet/IP, Modbus TCP | Direct |
| Trane | Tracer SC+ | BACnet, Modbus, LonTalk | Direct |
| Carrier | i-Vu | BACnet | Direct |
| Automated Logic | WebCTRL | BACnet, Modbus, MQTT, REST | Direct |
| Delta Controls | enteliBUS | BACnet IP/MS/TP/SC | Direct |
| Distech Controls | ECLYPSE | BACnet MS/TP, Modbus RTU/TCP | Direct |
| KMC Controls | Conquest | BACnet | Direct |
| Alerton | VAV / unitary | BACnet/IP | Direct |
| Reliable Controls | MACH-Pro | BACnet | Direct |
| Sauter | EY-modulo 5 | BACnet/IP | Direct |
| Priva | Blue ID / TC8 | BACnet IP/MS/TP | Direct |
| Loytec | L-INX / L-GATE | BACnet, Modbus RTU/TCP | Direct |
| Azbil | DDC controllers | BACnet MS/TP, selected models | Confirm |

## HVAC Plant & Pumps

| Brand | Product | Protocols / interface | Path |
|---|---|---|---|
| Danfoss | VLT HVAC Drive | BACnet, Modbus | Direct |
| Belimo | Actuators | BACnet, Modbus, KNX, MP-Bus | Direct |
| Grundfos | MIXIT / MAGNA3 | BACnet, Modbus | Direct |
| Daikin | VRV / VRF | BACnet/Modbus via iTM | Gateway |
| Mitsubishi Elec. | City Multi VRF | BMS gateway to be confirmed | Confirm |

## Lifts & Escalators

| Brand | Product | Protocols / interface | Path |
|---|---|---|---|
| Schindler | Digital services | On-site BACnet; cloud APIs | Direct |
| Otis | Building Mgmt API | Vendor cloud API | API |
| KONE | KONE APIs | Equipment Status API | API |
| TK Elevator | Equipment Data API | Vendor cloud API | API |

## IoT, IAQ & LoRaWAN Sensors

| Brand | Product | Protocols / interface | Path |
|---|---|---|---|
| Kaiterra | Sensedge | BACnet/IP, Modbus, MQTT | Direct |
| Awair | Omni | BACnet IP/MS/TP | Direct |
| uHoo | Aura | BACnet, Modbus, API | Direct |
| Vaisala | XMW85 | Modbus RTU | Direct |
| Airthings | Wave (Business) | MQTT, REST, webhooks | Direct |
| Milesight | AM300 / VS121 | LoRaWAN, open API | Direct |
| RAKwireless | WisGate RAK7437 | LoRaWAN, BACnet/IP | Direct |
| Dragino | End nodes / gateways | LoRaWAN, NB-IoT | Direct |
| Elsys | ERS / ELT / EMS | LoRaWAN, NB-IoT, wM-Bus | Direct |
| Netvox | R718 series | LoRaWAN | Direct |
| Decentlab | DL series | LoRaWAN | Direct |
| EnOcean | IoT Connector | Radio → MQTT middleware | Gateway |
| Disruptive Tech. | Wireless sensors | REST API | API |
| Aranet | Aranet4 / PRO | Connectivity to be confirmed | Confirm |
| Sensirion | OEM IAQ modules | Embedded in host devices | Confirm |

## Occupancy & People Counting

| Brand | Product | Protocols / interface | Path |
|---|---|---|---|
| Butlr | Heatic | Reporting API | API |
| Density | Open Areas | Data APIs | API |
| Xovis | 3D counting | Cloud API | API |
| Terabee | People Counting | Interface to be confirmed | Confirm |

## Energy & Sub-Meters

| Brand | Product | Protocols / interface | Path |
|---|---|---|---|
| Carlo Gavazzi | WM / EM series | Modbus RTU/TCP, BACnet | Direct |
| Accuenergy | Acuvim / AcuRev | Modbus RTU, BACnet | Direct |
| Socomec | COUNTIS / DIRIS | Modbus, M-Bus | Direct |
| Eastron | SDM630 | Modbus RTU | Direct |

## Utility Meters

| Brand | Product | Protocols / interface | Path |
|---|---|---|---|
| Kamstrup | MULTICAL | Wired M-Bus via master | Gateway |
| Landis+Gyr | E-series | M-Bus / utility head-end | Gateway |
| Diehl Metering | HYDRUS 2.0 | Readout variant per site | Confirm |
| Itron | OpenWay CENTRON | Utility head-end | Confirm |

## Integration Platforms

| Brand | Product | Protocols / interface | Path |
|---|---|---|---|
| J2 Innovations | FIN | BACnet, Modbus, KNX, OPC UA, MQTT | Direct |
| Ignition (IA) | SCADA | OPC UA, Modbus, BACnet/IP | Direct |
| Kepware (PTC) | KEPServerEX | Multi-protocol drivers, Modbus | Direct |

## How the 57 brands connect

| Count | Path | Meaning |
|---|---|---|
| 39 | Direct | Native BACnet, Modbus, OPC UA, MQTT, KNX or LoRaWAN |
| 4 | Gateway | Vendor gateway, M-Bus master or utility head-end |
| 7 | API | Lift and occupancy vendors' cloud APIs |
| 7 | Confirm | Interface varies by model; verified in the site survey |

**Contact:** Bonaventure Wong, Global CEO, Janus Digital · site-specific integration surveys on request

*Protocols per vendor documentation (product family named), checked 21 Oct 2026; support varies by model and firmware and is confirmed in the site survey. Brand names are trademarks of their respective owners; listing shows protocol compatibility only and implies no partnership or endorsement.*

*Janus Digital is the agentic AI platform that runs the world's real assets. © Janus Digital Global FZE, 2026*

## Open items before external use

- API path: the "How Janus build Digital Twin" deck lists eight protocols but not vendor cloud APIs — CTO to confirm before the seven API brands are shown as ready.
- 8 protocols, 200+ brands and <1 s come from that deck, not the 25-Aug claims sheet; 14 days is on the claims sheet.
- Headline claim: "already unifies" asserts live deployments on these brands; the sheet evidences protocol compatibility only (7 brands still Confirm). Verify field deployments per brand, or soften to "systems Janus is built to unify".

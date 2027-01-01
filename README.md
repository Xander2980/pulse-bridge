# <sub><img src="custom_components/pulse_bridge/brand/icon48.png" alt="" style="align:bottom;"></sub> Pulse Bridge for Tibber

Language / Sprache: [English](README.en.md) | [Deutsch](README.md)

[![In HACS öffnen](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Xander2980&repository=pulse-bridge&category=integration)

[![Release](https://img.shields.io/github/v/release/Xander2980/pulse-bridge?logo=github)](https://github.com/Xander2980/pulse-bridge/releases)
![Home Assistant ≥ 2026.9.0](https://img.shields.io/badge/Home_Assistant_%E2%89%A5-2026.9.0-41BDF5?logo=homeassistant&logoColor=white)
[![License Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue)](LICENSE)
[![Ask DeepWiki](https://img.shields.io/badge/Ask-DeepWiki-1e90ff)](https://deepwiki.com/Xander2980/pulse-bridge)
[![tests](https://img.shields.io/github/actions/workflow/status/Xander2980/pulse-bridge/tests.yaml?branch=main&label=tests)](https://github.com/Xander2980/pulse-bridge/actions/workflows/tests.yaml)
[![hassfest](https://img.shields.io/github/actions/workflow/status/Xander2980/pulse-bridge/hassfest.yaml?branch=main&label=hassfest)](https://github.com/Xander2980/pulse-bridge/actions/workflows/hassfest.yaml)

Lokale Home-Assistant-Integration für den **Tibber Pulse IR** und seine **Pulse Bridge**. Die Integration liest die Zählerdaten (OBIS-Werte) direkt von der Bridge in deinem LAN, per WebSocket-Push oder HTTP-Abfrage, ohne Umweg über die Tibber-Cloud oder einen zusätzlichen MQTT-Proxy.

> [!IMPORTANT]
> Dies ist ein **inoffizielles** Community-Projekt. Es ist nicht mit Tibber verbunden und wird von Tibber weder unterstützt noch empfohlen. „Tibber“ und „Tibber Pulse“ sind Namen der Tibber AS und werden hier nur verwendet, um die unterstützte Hardware zu beschreiben.

> [!NOTE]
> Pulse Bridge for Tibber ist eine unabhängige Weiterführung von [marq24/ha-tibber-pulse-local](https://github.com/marq24/ha-tibber-pulse-local) (Apache License 2.0). Herkunft, Urheberrecht und Änderungsliste stehen in [NOTICE](NOTICE).

### 💚 Support mich: ein Kaffee für den Puls ☕💓

**Dein Zähler hat Puls, mein Kaffeebecher ist leer.** Wenn dir die Integration hilft, füll ihn auf. 💚

[![Unterstütze mich auf Ko-fi](https://img.shields.io/badge/Ko--fi-Unterst%C3%BCtze_mich-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white)](https://ko-fi.com/xander29)

## Bilder

![Geräteseite in Home Assistant](images/ha-device.png)

![Diagnosewerte](images/ha-diagnostics.png)

## Voraussetzungen

- Home Assistant ab 2026.9.0
- [HACS](https://hacs.xyz) (oder manuelle Installation)
- Tibber Pulse IR mit Pulse Bridge (siehe unten)

## Unterstützte Hardware

- **Tibber Pulse IR** Lesekopf **mit Pulse Bridge** (das Zusatzgerät in der Steckdose).
- **Nicht unterstützt:** Tibber Pulse P1, HAN oder KM (z. B. in Schweden, Norwegen oder den Niederlanden). Diese Varianten haben keinen lokalen Webserver. Dafür gibt es z. B. [ha-tibber-pulse-mqtt](https://github.com/mrhedstrom/ha-tibber-pulse-mqtt).

Unterstützte Zähler-Kommunikationsarten der Bridge:

- SML 1.04
- Klartext
- IEC-62056.21
- Logarex
- Impulse (Blinks / kWh) über den Umgebungslichtsensor

Die Bridge bietet außerdem *AutoScanMode* und *Impulse über IR-Sensoren*. Diese werden noch nicht dekodiert. Nutzt dein Zähler eine davon, erstelle bitte einen [Protokoll-Bericht](https://github.com/Xander2980/pulse-bridge/issues/new?template=3-unsupported-type.yaml).

## Funktionen

- Lokaler Push über den WebSocket der Bridge (Standard) oder zyklische HTTP-Abfrage (Intervall ab 2 s).
- Sensoren für alle gängigen OBIS-Kennzahlen: Bezug/Einspeisung gesamt und je Tarif (Wh und kWh), aktuelle Leistung, Leistung/Spannung/Strom je Phase, Frequenz und Phasenwinkel.
- Statussensoren des Lesekopfs (Batteriespannung, Temperatur, RSSI/LQI, Funk-Sendeleistung, Laufzeit, Paketzähler) und der Bridge-Verbindung (zuletzt gesehen, letzte Daten, mittleres RSSI, Paketzustellrate, LQI, Verfügbarkeit).
- Erneute Anmeldung bei geändertem Bridge-Passwort, Neukonfiguration von Host/Einstellungen, Reparaturhinweis, wenn die Bridge-Firmware die Daten-Endpunkte nicht mehr liefert.
- Automatische Erkennung der Bridge-Firmware (alte `/data.json` und neue `/node_data.json`), auch bei Firmwarewechsel im Betrieb.
- Mehrere Pulse-Leseköpfe an einer Bridge (ein Integrationseintrag je Knoten).

## Parallelbetrieb mit `tibber_local`

Pulse Bridge for Tibber nutzt die eigene Domain **`pulse_bridge`**. Eine bestehende Installation der Originalintegration (`tibber_local`) bleibt **unangetastet**: Es wird keine Konfiguration übernommen, keine Entität umbenannt, und beide Integrationen können nebeneinander laufen. Die neuen Entitäten haben eigene Entitäts-IDs (Präfix standardmäßig `pulsebridge`) und eindeutige IDs, es gibt keine Kollisionen.

Zum Umstieg Pulse Bridge for Tibber hinzufügen, die neuen Entitäten prüfen und danach die alte Integration selbst entfernen. Langzeitstatistiken der alten Entitäten werden nicht automatisch übernommen, siehe [Troubleshooting & FAQ](docs/troubleshooting.md#can-i-keep-the-history-of-my-old-tibber_local-entities).

## Schnellstart

1. **Bridge vorbereiten:** Das Web-Frontend der Bridge muss dauerhaft aktiv sein (`webserver_force_enable`). Folge der [Vorbereitungsanleitung](docs/preparation.md), einschließlich der Abschlussprüfungen.
2. Per HACS (benutzerdefiniertes Repository) oder von Hand **installieren**, siehe [Installationsanleitung](docs/installation.md).

   [![Repository in HACS hinzufügen](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Xander2980&repository=pulse-bridge&category=integration)
3. Home Assistant **neu starten**.
4. **Integration hinzufügen:**

   [![Integration hinzufügen](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=pulse_bridge)

   Alle Optionen erklärt die [Konfigurationsanleitung](docs/configuration.md).

## Fehlerhilfe

Häufige Probleme, Debug-Log und Fragen: [Troubleshooting & FAQ](docs/troubleshooting.md) (englisch). Zuerst die [Vorbereitung](docs/preparation.md) prüfen: Das Web-Frontend der Bridge muss dauerhaft aktiv sein.

## Dokumentation (englisch)

| Dokument | Inhalt |
|---|---|
| [Preparation](docs/preparation.md) | Web-Frontend der Bridge aktivieren, Kopplung und Datenrate prüfen |
| [Installation](docs/installation.md) | HACS, manuelle Installation, Update, Entfernen |
| [Configuration & usage](docs/configuration.md) | Einrichtungsoptionen, Entitäten, mehrere Knoten, Neukonfiguration |
| [Troubleshooting & FAQ](docs/troubleshooting.md) | Häufige Probleme, Debug-Log, Fragen |
| [Bridge without Tibber contract](docs/non-tibber-customer.md) | Bridge mit eigenem MQTT-Broker betreiben |
| [Development](docs/development.md) | Projektaufbau, Tests, Release-Ablauf |
| [Changelog](CHANGELOG.md) | Versionsverlauf |
| [Contributing](CONTRIBUTING.md) · [Support](SUPPORT.md) · [Security](SECURITY.md) | Projektregeln |

## Danksagung

- [marq24](https://github.com/marq24) und die Mitwirkenden von [ha-tibber-pulse-local](https://github.com/marq24/ha-tibber-pulse-local), auf deren Arbeit dieses Projekt aufbaut.
- [@spacemanspiff2007](https://github.com/spacemanspiff2007) für [SmlLib](https://github.com/spacemanspiff2007/SmlLib), womit die SML-Daten dekodiert werden.

## Lizenz

Apache License 2.0, siehe [LICENSE](LICENSE) und [NOTICE](NOTICE).

## Unterstützen

[![Unterstütze mich auf Ko-fi](https://img.shields.io/badge/Ko--fi-Unterst%C3%BCtze_mich-FF5E5B?style=flat-square&logo=ko-fi&logoColor=white)](https://ko-fi.com/xander29)

## Tests

    pip install -r requirements_dev.txt
    pytest -q

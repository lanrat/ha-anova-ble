# Anova Precision Cooker (Bluetooth) for Home Assistant

[![Open your Home Assistant instance and open this repository in HACS.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=lanrat&repository=ha-anova-ble&category=integration)

Controls the discontinued [Anova](https://anovaculinary.com) Precision Cooker sous vide over Bluetooth Low Energy. It works without the Anova app or cloud, which no longer support these cookers. It uses the [pyanova-ble](https://github.com/lanrat/pyanova-ble) library.

This is an alternative to the [ESPHome Anova component](https://esphome.io/components/climate/anova/). Instead of dedicating an ESP32 to the cooker, it works with any Bluetooth adapter Home Assistant uses, including [ESPHome Bluetooth proxies](https://www.home-assistant.io/integrations/bluetooth/#remote-adapters-bluetooth-proxies) shared with other devices. Use one or the other: the cooker accepts only one connection at a time.

## Supported devices

- Anova Precision Cooker, original Bluetooth model.
- Anova Precision Cooker, discontinued Wi-Fi model. It also speaks Bluetooth, although this was never advertised on the device. Tested with firmware 2.7.6.

Newer cookers that work with the current Anova app use the built-in [Anova](https://www.home-assistant.io/integrations/anova) integration instead.

## Installation

Requires Home Assistant 2026.11 or newer.

1. Install [HACS](https://hacs.xyz).
2. Click the badge above, or add `https://github.com/lanrat/ha-anova-ble` as a custom repository of type **Integration**.
3. Download **Anova Precision Cooker (Bluetooth)**.
4. Restart Home Assistant.

## Setup

Make sure nothing else is connected to the cooker, such as the Anova app or an ESPHome node running the Anova component. The cooker is not discovered while another device is connected.

Home Assistant discovers the cooker when it is plugged in and in range of a Bluetooth adapter or proxy. It advertises as **Anova**. You can also add it from **Settings > Devices & services > Add integration**.

[![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=anova_ble)

## Entities

- **Climate**: starts and stops cooking, sets the target temperature, and shows the water temperature, in the unit the cooker is set to. The cooker accepts 0.0–99.5 °C or 32.0–211.8 °F.
- **Status** sensor: cooking, stopped, low water, power loss, heater error, or changed on the cooker.
- **Low water** binary sensor: on while the cooker shows the low water alarm.
- **Timer remaining** sensor, **Timer** switch (start/pause), and **Timer duration** number. The timer only runs while cooking.
- **Clear alarm** button.
- **Temperature unit** select (configuration).
- **Calibration offset** number (configuration, disabled by default).

## Data updates

While cooking, the integration keeps the connection open and reads the cooker every 30 seconds. While stopped, it connects every 5 minutes, reads the cooker, and disconnects, so the Bluetooth connection slot is free for other devices in between. After the cooker was unreachable, it reads it again as soon as it is seen again.

## Known limitations

- The cooker accepts one Bluetooth connection at a time and is not visible to other devices while Home Assistant is connected.
- For a few seconds after it is plugged in, the cooker does not answer. The integration tries again on its own.
- The integration does not use or configure the Wi-Fi of the Wi-Fi model.

## Troubleshooting

**The cooker is not discovered.** Make sure nothing else is connected to it. For an ESPHome node with the Anova component, remove `anova:` and its `ble_client:` from the node's configuration, or unplug the node. Move the cooker closer to a Bluetooth adapter or proxy.

**The entities are unavailable.** The cooker is unplugged, out of range, or connected to another device. The integration reconnects on its own once the cooker is back.

## Removal

Remove the integration from **Settings > Devices & services**, then remove it in HACS.

## License

Apache License 2.0. See [LICENSE](LICENSE).

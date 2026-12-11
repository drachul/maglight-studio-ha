# Maglight Studio

## Before you start

- Install [Tuya Local](https://github.com/make-all/tuya-local) (HACS) and add your lights
  controller to it. The export writes a device file into Tuya Local's `devices` folder.
- Get the controller's **device id** and **local key** (tinytuya's `devices.json`, fields `id`
  and `key`). The key changes every time the controller is re-paired.
- Give the controller a DHCP reservation so its IP stays the same.
- Enable packages in `configuration.yaml`, then restart Home Assistant once:

  ```yaml
  homeassistant:
    packages: !include_dir_named packages
  ```

## Configuration

| Option | Description |
| --- | --- |
| `device_id` | Controller `id` from `devices.json` |
| `device_key` | Controller local `key` from `devices.json` |
| `device_ip` | Controller IP address |
| `device_version` | Tuya protocol version, normally `3.5` |
| `saved_pattern_entity` | Tuya Local's **Saved pattern** select, e.g. `select.magnificent_lights_saved_pattern` |
| `reload_entity` | Any entity of the Tuya Local lights device, e.g. `light.magnificent_lights`; its config entry is reloaded after export |
| `write_ha_config` | Write the export straight into your HA config folder (otherwise only downloads are offered) |
| `auto_reload` | Reload Tuya Local, input_select and automations after export |
| `fake_device` | Try the UI without a controller; commands are only logged |

Restart the app after changing options.

## Using the app

The app has three tabs:

- **Control:** power, overall brightness, effect speed, solid colour, and the controller's live
  settings (bulb count, colour order, chip type, firmware), setup and restart. Bulb count and chip
  type are saved on the controller, so change them with care. **Keep after restart** stores what
  the lights are showing now, so it comes back after a power cut or restart; nothing else you
  send (trying or playing patterns) is stored. The exported Tuya Local file has a matching
  **Save to controller** button in Home Assistant.
- **Individual lights:** select bulbs and colour them, save selections as groups and colourings
  as layouts. **Live** sends each change straight away, and a layout can be stored on the
  controller so it survives a power cycle.
- **Patterns:** the pattern library, editor and Home Assistant export. On load, the preview shows
  what the lights are probably doing: whichever is newer of what the app last sent and the
  pattern last chosen in Home Assistant's Saved pattern select.

## Importing the Magnificent app's patterns

Either:

- Open the app, then use **Home Assistant → Import** to upload your `DEFAULT-DB-xx.db`, or
- Start the app once so it creates its config folder, `/app_configs/<id>_maglight_studio/`
  (the app configs share in the Samba app, or `/app_configs` in the SSH or Studio Code Server apps;
  File editor can't see it). Copy `DEFAULT-DB-xx.db` into it and restart the app. It is
  imported automatically while the library is empty.

## Exporting to Home Assistant

Tick **Include in Home Assistant export** on patterns (or the HA box next to a folder), open the
**Home Assistant** panel and choose **Write to Home Assistant**. The app writes:

- `custom_components/tuya_local/devices/magnificent_lighting_permanent.yaml`
- `packages/maglight.yaml` (folder + pattern dropdowns and their automations)

and then reloads Tuya Local, input selects and automations. Both files are regenerated on
every export, so don't edit them by hand. HACS updates of Tuya Local replace its `devices`
folder, so export again after updating Tuya Local.

The very first export adds a new package, which Home Assistant only picks up after a restart;
later exports reload without a restart.

## Network and security

The UI has no login of its own. The sidebar panel is shown to every Home Assistant user, not
only administrators, so anyone who can log in to Home Assistant can control your lights, edit
patterns and write the exported files into your HA config folder. The
direct port (8099) is disabled by default; if you enable it on the **Network** tab, anyone on
your network can control your lights and write to your HA config folder.

The app needs to reach the controller on your LAN (Tuya local protocol, TCP 6668).

## Disclaimer

Maglight Studio is an independent, unofficial project. It is not affiliated with, endorsed by,
or supported by Magnificent Lighting or Tuya. Use it at your own risk: sending unexpected
commands could affect how your lights behave, and may affect warranty or installer support.

# Changelog

## 0.2.0

- Update to [Maglight Studio v0.2](https://github.com/drachul/maglight-studio/releases/tag/v0.2):
  - New **Control** tab: power, brightness, speed, solid colour, the controller's live settings, setup and restart.
  - New **Individual lights** tab: colour single bulbs, save groups and layouts, store a layout on the controller.
  - The pattern preview starts from what the lights are probably showing, including the pattern last chosen in Home Assistant's Saved pattern select (read through the Supervisor, no token needed).

## 0.1.3

- Show the sidebar panel to all users, not only administrators.

## 0.1.2

- Fix startup crash (`unable to open database file`) when importing a `DEFAULT-DB-xx.db` from the app's config folder: it is now copied to the app's data folder before import.
- Docs: the app's config folder is `/app_configs/<id>_maglight_studio/`.

## 0.1.1

- Fix install failing with `pip: not found`: the base image is now set in the Dockerfile instead of `build.yaml`.

## 0.1.0

- First release, packaging Maglight Studio at upstream commit `12f1b92`.
- Sidebar panel through ingress.
- Controller settings from the app options.
- Exports write straight into the HA config folder and reload through the Supervisor (no long-lived token needed).
- First-start import of `DEFAULT-DB-xx.db` from the app's config folder.

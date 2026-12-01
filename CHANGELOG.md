# Changelog

What changed in each release of Coil, newest first. Each release's page has its downloads and their SHA-256: [releases](https://github.com/bluscape/coil-releases/releases).

## [0.2.11](https://github.com/bluscape/coil-releases/releases/tag/v0.2.11) (2026-12-01)

- **USB drivers and Zadig, explained.** The [guide](https://coil.zone/guide/#drivers) now says which driver Coil needs (Espressif's USB-JTAG driver, for the ESP32-S3, C6 and C3) and how to fix a board that Windows gave its own WinUSB driver. It also explains why an ESP-Prog needs no Zadig with Coil, while OpenOCD stops with "unable to open ftdi device" until Zadig swaps its driver.
- **Marketplace tags:** the extension is tagged `zadig` and `drivers` too, so searches for those find it.

## [0.2.10](https://github.com/bluscape/coil-releases/releases/tag/v0.2.10) (2026-11-30)

- **PlatformIO's first debug session works.** When PlatformIO sets up a session before an environment's first build, it asks GDB to `load` the program instead of flashing it with `monitor program_esp`. `coil-gdb` now finds that build in the project's `.pio\build` folder and flashes it with Coil's flasher, so the session stops in `app_main` like any other. In 0.2.9 that first session failed, and you had to build the environment once first.
- **Flash in GDB's memory map:** `coil-gdb` now tells GDB which memory is flash, as OpenOCD does, instead of calling it read-only. Breakpoints there work as before.
- **Failed memory writes are logged** with the reason, in `%LOCALAPPDATA%\Coil\logs\coil-gdb.log`.

## [0.2.9](https://github.com/bluscape/coil-releases/releases/tag/v0.2.9) (2026-11-30)

- **Debug from PlatformIO.** Set `debug_tool = custom` and point `debug_server` at `coil-gdb`. PlatformIO flashes through Coil's flasher (only changed 64 KB chunks are written) and stops in `app_main`. It works on the ESP32-C6, which PlatformIO's bundled OpenOCD doesn't support, and on an ESP-Prog left on FTDI's own driver. On an ESP32-S3, a step takes about 0.1 s instead of 0.6 s with PlatformIO's OpenOCD, and reading 4 KB of memory takes 0.7 s instead of 16 s. The [guide](https://coil.zone/guide/platformio/) has the lines to copy.
- **Why the app panicked:** when an ESP32-S3 or ESP32 app stops in ESP-IDF's panic handler, `coil-gdb` prints the reason (`abort() was called`, a failed assert and so on) in GDB's console.

## [0.2.8](https://github.com/bluscape/coil-releases/releases/tag/v0.2.8) (2026-11-24)

- **More than two breakpoints on the ESP32-S3 in Espressif-IDE** (or any GDB). The chip has two hardware breakpoints. From the third on, Coil writes a break instruction into the app in flash, as it already did in VS Code. A breakpoint is never refused. The newest gets a hardware slot and stops at once. One that has to wait in flash stops from the next reset, and GDB's console says so.
- **No more frozen Espressif-IDE.** Stop and Terminate no longer hang the IDE, Pause no longer ends in "Interrupt failed", and a board that loses power ends the session instead of leaving GDB waiting.
- **Faster resets with flash breakpoints:** Coil rewrites 4 KB at a time instead of whole blocks, under a second for the usual few.
- **Session logs** for VS Code and Espressif-IDE in `%LOCALAPPDATA%\Coil\logs`, each below 2 MB. Attach them to an issue when something goes wrong. `COIL_LOG=0` turns them off. The [guide](https://coil.zone/guide/#troubleshooting) has the details.
- **The firmware check** now also runs after flashing, so a board that didn't take the new build says so.
- **Fixed:** the clangd setup could write a `.clangd` that Espressif-IDE refuses to read ("expected a single document in the stream"), which broke its build.
- **Clearer USB-JTAG message** when Windows has given the board its generic WinUSB driver, which Coil can't reach. The message says how to fix it.

## [0.2.7](https://github.com/bluscape/coil-releases/releases/tag/v0.2.7) (2026-11-23)

- **Build profiles of your own.** Debug, Release, a signed release, a factory build: as many as the project needs, each with its own name, build folder and defaults files. The status bar switches between them, and Build, Flash, Monitor, F5, the Settings view and Release Image follow. Each keeps its own build, so switching never rebuilds the others.
- **The Build & Debug panel** (**Coil: Edit Build & Debug Configurations**, or **Edit profiles…** in the profile picker): build profiles and debug configurations as forms, with Apply and Revert. A debug configuration picks a profile, a connected board and whether to flash first. Coil writes `.vscode/settings.json` and `.vscode/launch.json` for you, and keeps everything else in them.
- **Projects from Espressif-IDE or Espressif's VS Code extension:** Coil finds their build configurations (`sdkconfig.defaults.debug` and `build_debug`, …, or `CMakePresets.json`) and offers them as profiles in one click.
- **Secure builds:** a profile with Secure Boot or flash encryption is treated as production firmware. F5 won't debug it, and Flash asks first every time, saying what can't be undone, then flashes over serial only. Build checks the signing key is there, and the Setup view warns when the key is tracked by git.
- **`coil-config --profile`** takes any profile's name.
- **Fixed:** a build could hang when Coil's fast build followed one that had fallen back to `idf.py`.

The [guide](https://coil.zone/guide/#build-profiles) has the details.

## [0.2.6](https://github.com/bluscape/coil-releases/releases/tag/v0.2.6) (2026-11-22)

- **An ESP-Prog in use by another program** (OpenOCD, another debug session, a serial terminal on its first COM port) is now named as busy. Before, Coil said its driver wasn't WinUSB and suggested reinstalling FTDI's driver, which didn't help.
- **On Open VSX:** VSCodium and other editors that use [Open VSX](https://open-vsx.org/extension/bluscape/coil) can install **Coil for ESP32** and get its updates there.

## [0.2.5](https://github.com/bluscape/coil-releases/releases/tag/v0.2.5) (2026-11-21)

- **Flashing over a serial port (`coil-flash --port`)** says what to try when the chip doesn't answer: replug the board or hold BOOT (the chip's own USB port), or put it in download mode by hand (USB-to-serial boards). It also says when the port went away during the attempt.
- **A port another program holds** (a serial monitor, a log capture) is retried for a few seconds, then named as busy instead of "Access is denied". A port that isn't there says so, and that a replug can change its COM number. For `coil-flash` and `coil-monitor`.
- **`coil-monitor --reset`** resets the chip once the port is open, so the start-up lines show. Without it the monitor still joins a running board without resetting it.
- **`coil-monitor --duration <seconds>`** stops after that long, for scripts.
- **Plain text when piped:** `coil-monitor` leaves out colour codes when its output goes to a file or another program (`--color always` keeps them). VS Code's monitor keeps ESP-IDF's colours.
- **The OTA data line** says why it's written on each flash: firmware with OTA updates changes it while it runs, and flashing puts it back so the board boots the build you flashed.
- **ESP-IDF projects only, for now:** the Marketplace page and the guide say so. Arduino sketches (Arduino IDE, arduino-cli, PlatformIO) don't work with Coil yet; Arduino-ESP32 support is planned.

## [0.2.4](https://github.com/bluscape/coil-releases/releases/tag/v0.2.4) (2026-11-21)

- **VS Code Marketplace:** install with `code --install-extension bluscape.coil`, or from the Extensions view. If you installed an earlier `.vsix`, uninstall it and install from the Marketplace once, so VS Code updates it for you.
- **A Marketplace page written for users:** what Coil does, getting started, the debug options, and links to the [guide](https://coil.zone/guide/), the [benchmarks](https://coil.zone/benchmarks/) and the issues.
- **Windows x64 package:** the extension is marked as Windows-only, so VS Code on macOS and Linux doesn't offer it until Coil runs there.
- **Support Coil:** Coil is free. If it saves you time, you can [buy us a coffee or donate](https://ko-fi.com/coilzone) toward its upkeep; the extension's page in VS Code has a **Sponsor** button for it.
- **License:** Open VSX is named next to the VS Code Marketplace as an official place to get Coil.

## [0.2.3](https://github.com/bluscape/coil-releases/releases/tag/v0.2.3) (2026-11-19)

- **ESP32-C3 just plugged in or fully reset:** the first reset that stops the chip for flashing makes its USB-JTAG report one error, and then works. Coil treated that error as fatal and fell back to a full chip reset, which brought the error back each time, so the flash or debug session failed. Coil now tries that reset a second time first. This affects VS Code (Flash and Debug), Espressif-IDE and `coil-flash`.

## [0.2.2](https://github.com/bluscape/coil-releases/releases/tag/v0.2.2) (2026-11-19)

- **Firmware with light sleep:** while the chip sleeps, its USB-JTAG doesn't answer. Coil (coil-gdb, coil-dap and coil-flash) now keeps trying for up to 20 s and halts the chip the moment it wakes, so flashing and debugging carry on normally. Before, the first try failed, for example Espressif-IDE's "flash every time" with "board … was reset or unplugged … endpoint STALL". Tested on the ESP32-C3.
- **VS Code setup checks no longer hang** when a board's driver stops answering: every check has a time limit, a slow one shows as a warning, and an ESP-Prog held by a stuck program reads "JTAG channel in use".
- **Coil: New Source File** works in projects opened through a short (8.3) Windows path.
- **The guide** has its own pages for [VS Code](https://coil.zone/guide/), [Espressif-IDE](https://coil.zone/guide/espressif-ide/) and [the command line](https://coil.zone/guide/cli/).

## [0.2.1](https://github.com/bluscape/coil-releases/releases/tag/v0.2.1) (2026-11-19)

- **Espressif-IDE:** Coil carries out the IDE's `program_esp_bins` startup command (its "flash every time" option), including build folders with spaces in their path. Before, Coil skipped it, the board kept its old firmware, and breakpoints such as `app_main` were never hit.
- **Clearer error when the debug configuration is for another chip:** Coil names the chip the configuration asks for, the boards that are connected, and what to change, instead of "no free ESP32-S3 board connected".

## [0.2.0](https://github.com/bluscape/coil-releases/releases/tag/v0.2.0) (2026-11-19)

- **ESP32-C3:** debugging (breakpoints in flash and RAM, stepping, variables, watchpoints; reset to `app_main` in about a second), flashing over JTAG (only the 64 KB chunks that changed; blank chips too) and over serial, and the serial monitor.
- **Watchpoints in GDB on the ESP32-C6 and C3** now show the old and new value (they stopped with a bare SIGTRAP before).
- The installer no longer reports a failed ESP-IDF install when ESP-IDF did install (EIM couldn't save its settings file).
- The programs carry the release version in their Windows version information.

## [0.1.0](https://github.com/bluscape/coil-releases/releases/tag/v0.1.0) (2026-11-18)

- First preview of Coil: fast ESP32 debugging and flashing over JTAG, for VS Code and Espressif-IDE, on Windows 10 and 11 (x64).

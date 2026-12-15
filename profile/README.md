<a href="https://arivemb.com/">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/ArivEmb/.github/main/profile/assets/banner-narrow.jpg">
    <img src="https://raw.githubusercontent.com/ArivEmb/.github/main/profile/assets/banner-wide.jpg" width="100%" alt="ArivEmb, Embedded Intelligence. From first boot to production: BSPs, firmware and platform software for embedded devices.">
  </picture>
</a>

### We write the software closest to the hardware.

ArivEmb is an embedded engineering team based in Germany. Silicon vendors and device makers come to us to get new chips and boards running, and to turn a working demo into firmware they can ship and maintain.

[**Website**](https://arivemb.com/) · [**Services**](https://arivemb.com/services/) · [**Open source**](https://arivemb.com/open-source/) · [**LinkedIn**](https://www.linkedin.com/company/arivemb/) · [**YouTube**](https://www.youtube.com/@ArivEmb)

<picture>
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/ArivEmb/.github/main/profile/assets/stack-narrow.png">
  <img src="https://raw.githubusercontent.com/ArivEmb/.github/main/profile/assets/stack-wide.png" width="100%" alt="The layers we work on, top to bottom: product (firmware applications, Qt and LVGL interfaces), connectivity (networking, Bluetooth, USB, CAN), operating system (Zephyr, FreeRTOS, NuttX, Linux, Yocto), BSP and drivers (bring-up, boot chain, HAL, devicetree), silicon (Arm, RISC-V, x86, FPGA). Security and validation span all layers.">
</picture>

## Services

| Area | What you get |
|---|---|
| [**Zephyr RTOS**](https://arivemb.com/zephyr-rtos/) | Board and SoC ports, drivers, connectivity, power and upstream patches. Our team has worked with Zephyr since 2016. |
| [**Embedded Linux and Yocto**](https://arivemb.com/embedded-linux-yocto/) | BSPs, kernel and bootloader work, reproducible distributions. |
| [**Porting**](https://arivemb.com/porting/) | FreeRTOS to Zephyr, Linux to RTOS, and off ageing vendor SDKs. |
| [**Device security**](https://arivemb.com/device-security/) | Root of Trust, secure boot, signed updates and engineering work for the Cyber Resilience Act. |
| [**Physical AI**](https://arivemb.com/physical-ai/) | The real-time platform under robots: sensors, actuators, control interfaces, ROS 2. |
| [**Embedded DX**](https://arivemb.com/embedded-dx/) | AI-assisted workflows for Zephyr, Yocto and FPGA teams, with engineers in charge of review and release. |
| [**Training**](https://arivemb.com/training/) | Zephyr, Embedded Linux and Yocto, and AI for embedded engineers. |

## Upstream first

We send fixes to the projects we build on, including the release branches people ship on.

<picture>
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/ArivEmb/.github/main/profile/assets/stats-narrow.svg">
  <img src="https://raw.githubusercontent.com/ArivEmb/.github/main/profile/assets/stats-wide.svg" width="100%" alt="Open source contribution totals">
</picture>

<!-- stats:start -->
| Project | Focus | Merged | Open | Closed | Total |
|---|---|--:|--:|--:|--:|
| [Zephyr RTOS](https://github.com/zephyrproject-rtos/zephyr) | Microchip PIC32CZ CA and PIC32CM SG/GC bring-up, STM32H5 USB, display and touch, Efinix Sapphire, Bluetooth LE Audio and ISO, audio codec drivers, MCUmgr, hardened network parsers with libFuzzer harnesses | [94](https://github.com/zephyrproject-rtos/zephyr/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Amerged) | [61](https://github.com/zephyrproject-rtos/zephyr/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Aopen) | [20](https://github.com/zephyrproject-rtos/zephyr/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Aclosed+is%3Aunmerged) | [175](https://github.com/zephyrproject-rtos/zephyr/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka) |
| [LVGL](https://github.com/lvgl/lvgl) | STM32 display drivers: LTDC D-cache on Cortex-M55, HAL callbacks, NemaGFX pool sizing, DMA2D and canvas | [6](https://github.com/lvgl/lvgl/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Amerged) | [2](https://github.com/lvgl/lvgl/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Aopen) | [0](https://github.com/lvgl/lvgl/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Aclosed+is%3Aunmerged) | [8](https://github.com/lvgl/lvgl/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka) |
| [Zephyr Microchip HAL](https://github.com/zephyrproject-rtos/hal_microchip) | Register mappings for PIC32C and SAM peripherals: SERCOM, USART, SPI, USB, RTC | [5](https://github.com/zephyrproject-rtos/hal_microchip/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Amerged) | [1](https://github.com/zephyrproject-rtos/hal_microchip/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Aopen) | [0](https://github.com/zephyrproject-rtos/hal_microchip/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Aclosed+is%3Aunmerged) | [6](https://github.com/zephyrproject-rtos/hal_microchip/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka) |
| [Google Bumble](https://github.com/google/bumble) | LE Audio ISO and BIG sync handling, SMP pairing correctness, serial resync | [4](https://github.com/google/bumble/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Amerged) | [0](https://github.com/google/bumble/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Aopen) | [0](https://github.com/google/bumble/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Aclosed+is%3Aunmerged) | [4](https://github.com/google/bumble/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka) |
| [MCUboot](https://github.com/mcu-tools/mcuboot) | Serial recovery robustness, RISC-V boot fixes, simulator coverage | [4](https://github.com/mcu-tools/mcuboot/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Amerged) | [1](https://github.com/mcu-tools/mcuboot/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Aopen) | [0](https://github.com/mcu-tools/mcuboot/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Aclosed+is%3Aunmerged) | [5](https://github.com/mcu-tools/mcuboot/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka) |
| [nRF Connect SDK](https://github.com/nrfconnect/sdk-nrf) | nRF Audio: codec integration and audio clock drift, MPSL in simulation | [1](https://github.com/nrfconnect/sdk-nrf/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Amerged) | [2](https://github.com/nrfconnect/sdk-nrf/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Aopen) | [0](https://github.com/nrfconnect/sdk-nrf/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Aclosed+is%3Aunmerged) | [3](https://github.com/nrfconnect/sdk-nrf/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka) |
| [pylink](https://github.com/square/pylink) | J-Link version detection from the library file name | [1](https://github.com/square/pylink/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Amerged) | [0](https://github.com/square/pylink/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Aopen) | [0](https://github.com/square/pylink/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Aclosed+is%3Aunmerged) | [1](https://github.com/square/pylink/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka) |
| [Siddharth-Vadapalli-at-TI/zephyr](https://github.com/Siddharth-Vadapalli-at-TI/zephyr) |  | [0](https://github.com/Siddharth-Vadapalli-at-TI/zephyr/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Amerged) | [0](https://github.com/Siddharth-Vadapalli-at-TI/zephyr/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Aopen) | [1](https://github.com/Siddharth-Vadapalli-at-TI/zephyr/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Aclosed+is%3Aunmerged) | [1](https://github.com/Siddharth-Vadapalli-at-TI/zephyr/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka) |
| [nrfx](https://github.com/nordicsemi/nrfx) | nRF5340 MDK: barrier after the UICR NFCPINS write | [0](https://github.com/nordicsemi/nrfx/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Amerged) | [1](https://github.com/nordicsemi/nrfx/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Aopen) | [0](https://github.com/nordicsemi/nrfx/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Aclosed+is%3Aunmerged) | [1](https://github.com/nordicsemi/nrfx/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka) |
| [Renode](https://github.com/renode/renode-infrastructure) | Peripheral models: STM32H5 FDCAN | [0](https://github.com/renode/renode-infrastructure/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Amerged) | [0](https://github.com/renode/renode-infrastructure/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Aopen) | [1](https://github.com/renode/renode-infrastructure/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka+is%3Aclosed+is%3Aunmerged) | [1](https://github.com/renode/renode-infrastructure/pulls?q=is%3Apr+author%3ATheArkadiuszGrzelka) |

<details>
<summary><b>Backports to release branches</b></summary>

- fix(nema_gfx): size the STM32 memory pool by LV_USE_NEMA_VG (#10828): [release/v9.6](https://github.com/lvgl/lvgl/pull/10987)
- fix(st_ltdc): clean D-cache on Cortex-M55 (v9.6 backport): [release/v9.6](https://github.com/lvgl/lvgl/pull/11182)
- Bluetooth: Controller: Do not pass NULL to memcpy in HCI reports: [v3.7 LTS (open)](https://github.com/zephyrproject-rtos/zephyr/pull/124076) [v4.4 (open)](https://github.com/zephyrproject-rtos/zephyr/pull/124075) [v4.5](https://github.com/zephyrproject-rtos/zephyr/pull/124077)
- Bluetooth: Controller: Fix ISO Sync Receiver BIS payload dereferencing: [v3.7 LTS](https://github.com/zephyrproject-rtos/zephyr/pull/123335)
- Bluetooth: Controller: Release held ISO Rx PDUs on BIG sync terminate: [v3.7 LTS](https://github.com/zephyrproject-rtos/zephyr/pull/123110) [v4.3](https://github.com/zephyrproject-rtos/zephyr/pull/123336) [v4.4](https://github.com/zephyrproject-rtos/zephyr/pull/123337)
- mgmt: mcumgr: os: refuse an echo request that carries no data: [v3.7 LTS](https://github.com/zephyrproject-rtos/zephyr/pull/118697) [v4.3](https://github.com/zephyrproject-rtos/zephyr/pull/118699) [v4.4](https://github.com/zephyrproject-rtos/zephyr/pull/118700)
- mgmt: mcumgr: transport: serial: Fix unaligned frame header read: [v3.7 LTS](https://github.com/zephyrproject-rtos/zephyr/pull/117128) [v4.3](https://github.com/zephyrproject-rtos/zephyr/pull/117127) [v4.4](https://github.com/zephyrproject-rtos/zephyr/pull/117124)
- net: sockets: tls: fix close() and SHUT_RD during a blocked recv(): [v3.7 LTS](https://github.com/zephyrproject-rtos/zephyr/pull/128096) [v4.4](https://github.com/zephyrproject-rtos/zephyr/pull/128098) [v4.5](https://github.com/zephyrproject-rtos/zephyr/pull/128099)
- net: tftp: reject a filename or mode too long for a request: [v4.4](https://github.com/zephyrproject-rtos/zephyr/pull/121503)
- net: tftp: terminate the error message before it reaches the callback: [v3.7 LTS](https://github.com/zephyrproject-rtos/zephyr/pull/121305) [v4.3](https://github.com/zephyrproject-rtos/zephyr/pull/121306) [v4.4](https://github.com/zephyrproject-rtos/zephyr/pull/121307)
- net: tftp: validate the source of every datagram the client receives: [v3.7 LTS](https://github.com/zephyrproject-rtos/zephyr/pull/120932) [v4.3](https://github.com/zephyrproject-rtos/zephyr/pull/120933) [v4.4](https://github.com/zephyrproject-rtos/zephyr/pull/120934)

</details>
<!-- stats:end -->

<sub>Public pull requests by [Arkadiusz Grzelka](https://github.com/TheArkadiuszGrzelka), refreshed daily. Counts include backports that carry the same commits, also those opened by a bot or a maintainer.</sub>

## Got a board that won't boot?

Tell us the board, the software you have today and the milestone you need to hit. [Get in touch](https://arivemb.com/contact/) or write to [helloworld@arivemb.com](mailto:helloworld@arivemb.com).

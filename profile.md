# Brunda Marpadaga — Candidate Profile
Last updated: 2026-07-31

## Contact
- Name: Brunda Marpadaga
- Email: brundamarpadaga@gmail.com
- Phone: [redacted for this public example — put your own here]
- LinkedIn: linkedin.com/in/brundamarpadaga
- GitHub: github.com/brundamarpadaga
- Portfolio: https://brundamarpadaga.github.io/portfolio-brunda/index.html
- Location: Portland, Oregon

## Target roles
Embedded Firmware Engineer, Embedded Systems Engineer, FPGA Engineer, Post-Silicon/Hardware Validation Engineer.
Open to full-time and part-time/contract (e.g. Upwork) roles. Currently prioritizing firmware over design-verification roles, though DV/validation background is genuine and can be leaned on when the posting calls for it.

## Work authorization (important — read before triaging postings)
[Redacted for this public example — replace with your own citizenship/visa status, e.g. "U.S. citizen," "green card holder," or "F-1 OPT, no sponsorship needed for N years."]
- SKIP any posting that requires U.S. citizenship, a green card, or ITAR/EAR "U.S. Person" status (e.g. defense/aerospace roles handling export-controlled tech, most roles requiring a security clearance or clearance-eligibility). These are hard blockers, not just a preference.
- DO NOT skip postings just because they say "no sponsorship available," "must not require sponsorship now or in the future," or similar — she doesn't need sponsorship right now, so these are fine to apply to. Only skip on sponsorship grounds if a posting requires a status she can't attest to (e.g. explicitly requires citizenship/green card as above).
- If a posting's authorization requirement is ambiguous, log it as "found - needs review" rather than guessing, and note the ambiguity.

## Education
Portland State University, Oregon — M.S. Electrical and Computer Engineering, graduated Dec 2025. GPA 3.85/4.
Coursework: Microprocessor System Design, Computer Architecture, SOC Design with FPGAs, Embedded Design with FPGAs, Emulation and Functional Specification Verification, Post-Silicon Validation, Embedded Systems Programming, Introduction to SystemVerilog, Workshop on Python Scripting.
Vasavi College of Engineering, India — B.E. Electronics and Communications Engineering, 2020–2023.
Government Institute of Electronics — Diploma in Embedded Systems, 2016–2019.

## Work experience
**Android Developer (Open Source Contributor), Greenstand** — Mar 2026–Present, Remote.
Developed/maintained components for the Treetracker Android & Wallet App using Kotlin and Jetpack Compose. Collaborated with distributed contributors via Git; opened PRs, code review, GitHub Actions CI.

**Associate Software Engineer, Prodapt** — Jul 2022–Dec 2023, Hyderabad, India.
Full-stack web apps using Java SpringBoot and MongoDB, RESTful APIs, AngularJS, Docker, Agile/Git workflows.

**Research Trainee, IIIT Hyderabad (Research Affiliate Program)** — Apr 2022–Jun 2022.
Workshop on IoT and oneM2M for Smart Cities; air pollution monitoring system, team of 4.

**Failure Analysis Intern, Electronics Corporation of India Limited (ECIL)** — May 2019–Nov 2019, Hyderabad, India.
In-circuit/functional testing, root-cause analysis, schematic review, IC replacement, calibration for Smart Energy Meters production.

## Technical skills (only real, hands-on — do not add anything not listed here)
- Languages: C/C++, SystemVerilog, Kotlin, Java, Assembly; working knowledge of Python, Bash, TCL, MATLAB
- Embedded/Firmware: Bare-metal programming, FreeRTOS, RTOS inter-task communication, device drivers (I2C written from scratch), bootloaders, sensor interfacing, schematic/datasheet reading
- Embedded Linux: PetaLinux, Yocto/BitBake, device-tree debugging, kernel driver debugging (device-tree & kernel driver issues), cross-compilation
- Hardware platforms: Xilinx Zynq-7000 (Zybo Z7-20), MicroBlaze soft-core, Nexys A7-100t FPGA, ARM Cortex-A9, STM32, ESP32/ESP8266, Arduino
- Android: Kotlin, Jetpack Compose, ViewModel, Flows, Retrofit, MVVM, Android Studio (application-layer only — no HAL/HWC/SurfaceFlinger/framework-level experience)
- Protocols: I2C, SPI, UART, AXI, TCP/IP, MQTT (incl. MQTT/TLS), Wishbone; familiar with CAN, RISC-V
- Tools: Vivado, Vitis, Questasim, STM32CubeIDE, CMake, Git, GDB, Valgrind, JTAG debugging, J-Link/Segger Ozone, Multisim, SPICE, Siemens Veloce emulator (SCEMI pipes, DPI)
- Test equipment: Oscilloscope, Logic analyzer, Multimeter

## Explicitly NOT experienced with (do not claim these on applications)
- Rockchip / RK3xxx SoCs or any Rockchip BSP work
- Android framework/display-pipeline internals: SurfaceFlinger, Hardware Composer (HWC), display HAL modification
- Any RTOS other than FreeRTOS (no Zephyr, VxWorks, ThreadX, etc.)
- RISC-V is coursework-familiarity only, not production experience
- No professional embedded firmware job yet — current firmware/FPGA work is academic + personal projects, not paid employment

## Key projects (for cover letters / "tell us about a project" fields)
1. **Embedded Linux Firmware bring-up: BME280 + MQTT/TLS + Ethernet on Zynq-7000 SoC (Zybo Z7-20)** — AXI GPIO & AXI IIC in FPGA fabric, PetaLinux/Yocto, C firmware, OLED (SSD1306), MQTT/TLS publish to HiveMQ Cloud. Debugged a TLS handshake failure back to a missing battery-backed RTC (stale boot clock breaking cert-date validation); fixed with an NTP sync hooked into the DHCP interface script.
2. **FPGA-based LED Intensity Control (TSL2561 + closed-loop PID) — FreeRTOS on MicroBlaze/Nexys-A7** — wrote I2C driver from scratch, PID loop driving PWM LED output.
3. **Cache-Aware Accelerator Design: ACP vs HP memory path benchmark on Zynq-7020** — bare-metal C validation tests on ARM Cortex-A9, AXI DMA, tiled matmul accelerator; ACP 1.5–1.9x faster than HP0; HLS accelerator up to 4.89x over software matmul.
4. **SystemVerilog Testbench for TinyALU on Siemens Veloce Emulator** — hardware emulation, SCEMI pipes, DPI calls, HDL-HVL interfaces.
5. **Smart Transit Display & Android App** — Kotlin/Jetpack Compose app talking to an ESP32 over MQTT, live TriMet transit API data.
6. **ESP8266 Remote Infant Monitoring System** — 3 sensors, ThingSpeak over HTTP, servo automation, IFTTT alerts.
7. **SystemVerilog RTL 5-stage pipelined MIPS processor** — forwarding logic, reduced stall penalties ~90%.

## Standard short bio (for "about you" fields)
Embedded systems engineer (M.S. ECE, Portland State) with hands-on experience across the stack — FPGA bring-up in Vivado, embedded Linux on Zynq via PetaLinux/Yocto, bare-metal and FreeRTOS firmware, and Android app development. Debugs bottom-up: physical layer → FPGA bitstream → device tree → driver → application. Currently building toward professional embedded firmware roles after a masters focused on FPGA design, embedded systems, and post-silicon validation.

## Additional verified skills from GitHub (real, hands-on, not yet on any resume)
Source: github.com/brundamarpadaga, checked 2026-07-30. Only include these in an application if the posting actually calls for them — don't pad every application with all of these.
- **Asynchronous FIFO / clock-domain-crossing (CDC) design** — repo `team_10_Async_FIFO`, SystemVerilog
- **ARM PMU (Performance Monitor Unit) counters** for cache/performance profiling — repo `Cache-Aware-Accelerator-Design` (beyond what's on the resume, which only mentions SCU/cache-warm data)
- **STM32F767ZI bring-up with FreeRTOS**, custom TSL2561 I2C driver, three-task architecture with a queue-based producer/consumer pattern — repo `stm32-TSL2561-OLED`. Distinct from the Nexys-A7/MicroBlaze TSL2561 project already on the resume; stronger evidence of real RTOS task/queue design, not just "familiar with FreeRTOS."
- **Bare-metal STM32 programming** (no RTOS) — repo `stm32-baremetal`
- Active, ongoing SystemVerilog RTL practice — repo `RTLfromBasicsAgain`, updated recently
- `learning-data-structures---algorithms` (C) — matches the LeetCode/C practice already in her task list; can point to this repo as evidence of active work, not just a stated intention

## Resume file to use
Default to the firmware-focused resume for firmware/embedded roles, the validation resume for hardware-validation/post-silicon roles. Do not fabricate content beyond what's in this profile or the uploaded resumes.

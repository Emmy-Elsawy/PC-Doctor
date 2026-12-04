# Knowledge Specification (FROZEN)

This is the authoritative knowledge specification. Do not modify without explicit
team approval. Both implementations must encode exactly this content.

## Symptoms (22)

| ID | Symbol | Category | Question |
|---|---|---|---|
| S01 | `high_temperature` | Overheating | Does your computer become unusually hot? |
| S02 | `loud_fan` | Overheating | Is the cooling fan unusually loud? |
| S03 | `poor_airflow` | Overheating | Do you notice weak airflow from the vents? |
| S04 | `unexpected_shutdown` | Overheating | Does your computer shut down unexpectedly? |
| S05 | `battery_drains_fast` | Power | Does the battery drain unusually quickly? |
| S06 | `only_works_with_charger` | Power | Does the laptop turn off when unplugged? |
| S07 | `not_charging` | Power | Does the battery fail to charge? |
| S08 | `no_power` | Power | Does the computer show no signs of power? |
| S09 | `power_on_no_display` | Startup | Does the computer turn on but show a blank screen? |
| S10 | `boot_error` | Startup | Do you see a boot error or operating system loading failure? |
| S11 | `repeated_beep` | Startup | Do you hear repeated beep sounds during startup? |
| S12 | `frequent_crashes` | Startup | Does your computer frequently freeze or crash? |
| S13 | `slow_performance` | Performance | Is your computer unusually slow? |
| S14 | `high_cpu_usage` | Performance | Is CPU usage unusually high? |
| S15 | `insufficient_memory` | Performance | Does your computer run out of available memory? |
| S16 | `wifi_disabled` | Network | Is Wi-Fi disabled or unavailable? |
| S17 | `cannot_connect_wifi` | Network | Can your computer detect Wi-Fi networks but not connect? |
| S18 | `connected_no_internet` | Network | Does Wi-Fi show connected but there is no internet? |
| S19 | `other_devices_no_internet` | Network | Do other devices also have no internet connection? |
| S20 | `charger_fails_known_good_test` | Power | Does the charger also fail when tested with a compatible working device? |
| S21 | `external_monitor_works` | Startup | Does an external monitor display an image when your laptop screen is blank? |
| S22 | `background_apps_high` | Performance | Are many background applications consuming significant resources? |

## Categories

| Category | Symptoms |
|---|---|
| Overheating | S01, S02, S03, S04 |
| Power | S05, S06, S07, S08, S20 |
| Startup | S09, S10, S11, S12, S21 |
| Performance | S13, S14, S15, S22 |
| Network | S16, S17, S18, S19 |

## Causes (20)

| ID | Internal id | Name | Category | Rule |
|---|---|---|---|---|
| C01 | `dust_blocked_ventilation` | Dust-blocked ventilation | Overheating | R01 |
| C02 | `cooling_fan_malfunction` | Cooling fan malfunction | Overheating | R02 |
| C03 | `excessive_system_load` | Excessive system load | Overheating/Performance | R03 |
| C04 | `thermal_shutdown_risk` | Thermal shutdown risk | Overheating | R04 |
| C05 | `battery_degradation` | Battery degradation | Power | R05 |
| C06 | `charger_problem` | Charger or charging adapter problem | Power | R06 |
| C07 | `battery_or_charging_circuit` | Battery or charging circuit problem | Power | R07 |
| C08 | `power_supply_problem` | Power supply or power connection problem | Power | R08 |
| C09 | `ram_detection_problem` | RAM detection or memory problem | Startup | R09 |
| C10 | `boot_configuration_problem` | Boot configuration problem | Startup | R10 |
| C11 | `storage_or_os_problem` | Storage device or operating system problem | Startup | R11 |
| C12 | `display_or_graphics_problem` | Possible display or graphics hardware problem | Startup | R12 |
| C13 | `high_cpu_consumption` | High CPU resource consumption | Performance | R13 |
| C14 | `insufficient_available_ram` | Insufficient available RAM | Performance | R14 |
| C15 | `background_apps_consuming` | Background applications consuming resources | Performance | R15 |
| C16 | `general_performance_degradation` | General performance degradation | Performance | R16 |
| C17 | `wifi_adapter_disabled` | Wi-Fi adapter disabled | Network | R17 |
| C18 | `wifi_auth_problem` | Wi-Fi authentication or connection problem | Network | R18 |
| C19 | `router_or_isp_problem` | Router or internet service problem | Network | R19 |
| C20 | `computer_network_config` | Computer-specific network configuration problem | Network | R20 |

## Rules (20) — authoritative

Positive condition = symptom answered `yes`. Negative condition (`NOT`) = symptom
answered `no` explicitly. `unknown` satisfies neither.

| Rule | Conditions | Conclusion |
|---|---|---|
| R01 | S01 AND S03 AND NOT S02 | C01 |
| R02 | S01 AND S02 AND S03 | C02 |
| R03 | S01 AND S14 | C03 |
| R04 | S01 AND S04 | C04 |
| R05 | S05 AND S06 | C05 |
| R06 | S07 AND S20 | C06 |
| R07 | S07 AND NOT S20 | C07 |
| R08 | S08 | C08 |
| R09 | S09 AND S11 | C09 |
| R10 | S10 AND NOT S12 | C10 |
| R11 | S10 AND S12 | C11 |
| R12 | S09 AND S21 | C12 |
| R13 | S13 AND S14 AND NOT S22 | C13 |
| R14 | S13 AND S15 | C14 |
| R15 | S13 AND S14 AND S22 | C15 |
| R16 | S13 AND S12 | C16 |
| R17 | S16 | C17 |
| R18 | S17 | C18 |
| R19 | S18 AND S19 | C19 |
| R20 | S18 AND NOT S19 | C20 |

## Solutions (20)

| Cause | Solution |
|---|---|
| C01 | Clean ventilation openings and remove dust safely. |
| C02 | Inspect the cooling fan and cooling system. |
| C03 | Identify resource-intensive processes and reduce unnecessary system load. |
| C04 | Stop intensive use, allow the computer to cool, and inspect the cooling system. |
| C05 | Check battery health and consider battery replacement if necessary. |
| C06 | Inspect the adapter, cable, and charging connection. |
| C07 | Check battery condition and have the charging circuit inspected. |
| C08 | Check the outlet, cable, adapter, and power supply. |
| C09 | Check RAM seating and run a memory diagnostic. |
| C10 | Check BIOS/UEFI boot order and boot configuration. |
| C11 | Check storage health and attempt operating-system repair. |
| C12 | Inspect display connections and graphics hardware; seek professional assistance if needed. |
| C13 | Identify processes consuming excessive CPU resources. |
| C14 | Close unnecessary applications and investigate memory usage. |
| C15 | Disable unnecessary startup and background applications. |
| C16 | Check system logs, available storage, and overall system health. |
| C17 | Enable Wi-Fi and check airplane mode. |
| C18 | Verify the Wi-Fi password and reconnect. |
| C19 | Restart the router and check the internet service. |
| C20 | Restart the network adapter, check IP configuration, and run network diagnostics. |

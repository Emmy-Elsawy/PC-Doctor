
% =========================================================
% PC DOCTOR - PROLOG KNOWLEDGE BASE
% Role: P1 - Knowledge Base
% Architecture: Structured Rule Facts
% =========================================================

% ---------------------------------------------------------
% 1. CATEGORIES
% category(CategoryName, ListOfSymptomIDs).
% ---------------------------------------------------------

category('Overheating', ['S01', 'S02', 'S03', 'S04']).
category('Power', ['S05', 'S06', 'S07', 'S08', 'S20']).
category('Startup', ['S09', 'S10', 'S11', 'S12', 'S21']).
category('Performance', ['S13', 'S14', 'S15', 'S22']).
category('Network', ['S16', 'S17', 'S18', 'S19']).


% ---------------------------------------------------------
% 2. SYMPTOMS
% symptom(ID, InternalSymbol, Category, Question).
% ---------------------------------------------------------

symptom('S01', high_temperature, 'Overheating',
        "Does your computer become unusually hot?").

symptom('S02', loud_fan, 'Overheating',
        "Is the cooling fan unusually loud?").

symptom('S03', poor_airflow, 'Overheating',
        "Do you notice weak airflow from the vents?").

symptom('S04', unexpected_shutdown, 'Overheating',
        "Does your computer shut down unexpectedly?").

symptom('S05', battery_drains_fast, 'Power',
        "Does the battery drain unusually quickly?").

symptom('S06', only_works_with_charger, 'Power',
        "Does the laptop turn off when unplugged?").

symptom('S07', not_charging, 'Power',
        "Does the battery fail to charge?").

symptom('S08', no_power, 'Power',
        "Does the computer show no signs of power?").

symptom('S09', power_on_no_display, 'Startup',
        "Does the computer turn on but show a blank screen?").

symptom('S10', boot_error, 'Startup',
        "Do you see a boot error or operating system loading failure?").

symptom('S11', repeated_beep, 'Startup',
        "Do you hear repeated beep sounds during startup?").

symptom('S12', frequent_crashes, 'Startup',
        "Does your computer frequently freeze or crash?").

symptom('S13', slow_performance, 'Performance',
        "Is your computer unusually slow?").

symptom('S14', high_cpu_usage, 'Performance',
        "Is CPU usage unusually high?").

symptom('S15', insufficient_memory, 'Performance',
        "Does your computer run out of available memory?").

symptom('S16', wifi_disabled, 'Network',
        "Is Wi-Fi disabled or unavailable?").

symptom('S17', cannot_connect_wifi, 'Network',
        "Can your computer detect Wi-Fi networks but not connect?").

symptom('S18', connected_no_internet, 'Network',
        "Does Wi-Fi show connected but there is no internet?").

symptom('S19', other_devices_no_internet, 'Network',
        "Do other devices also have no internet connection?").

symptom('S20', charger_fails_known_good_test, 'Power',
        "Does the charger also fail when tested with a compatible working device?").

symptom('S21', external_monitor_works, 'Startup',
        "Does an external monitor display an image when your laptop screen is blank?").

symptom('S22', background_apps_high, 'Performance',
        "Are many background applications consuming significant resources?").


% ---------------------------------------------------------
% 3. CAUSES
% cause(ID, InternalID, DisplayName, Categories, RuleID).
% Categories is a list because a cause may belong to
% more than one category.
% ---------------------------------------------------------

cause('C01', dust_blocked_ventilation,
      "Dust-blocked ventilation",
      ['Overheating'], 'R01').

cause('C02', cooling_fan_malfunction,
      "Cooling fan malfunction",
      ['Overheating'], 'R02').

cause('C03', excessive_system_load,
      "Excessive system load",
      ['Overheating', 'Performance'], 'R03').

cause('C04', thermal_shutdown_risk,
      "Thermal shutdown risk",
      ['Overheating'], 'R04').

cause('C05', battery_degradation,
      "Battery degradation",
      ['Power'], 'R05').

cause('C06', charger_problem,
      "Charger or charging adapter problem",
      ['Power'], 'R06').

cause('C07', battery_or_charging_circuit,
      "Battery or charging circuit problem",
      ['Power'], 'R07').

cause('C08', power_supply_problem,
      "Power supply or power connection problem",
      ['Power'], 'R08').

cause('C09', ram_detection_problem,
      "RAM detection or memory problem",
      ['Startup'], 'R09').

cause('C10', boot_configuration_problem,
      "Boot configuration problem",
      ['Startup'], 'R10').

cause('C11', storage_or_os_problem,
      "Storage device or operating system problem",
      ['Startup'], 'R11').

cause('C12', display_or_graphics_problem,
      "Possible display or graphics hardware problem",
      ['Startup'], 'R12').

cause('C13', high_cpu_consumption,
      "High CPU resource consumption",
      ['Performance'], 'R13').

cause('C14', insufficient_available_ram,
      "Insufficient available RAM",
      ['Performance'], 'R14').

cause('C15', background_apps_consuming,
      "Background applications consuming resources",
      ['Performance'], 'R15').

cause('C16', general_performance_degradation,
      "General performance degradation",
      ['Performance'], 'R16').

cause('C17', wifi_adapter_disabled,
      "Wi-Fi adapter disabled",
      ['Network'], 'R17').

cause('C18', wifi_auth_problem,
      "Wi-Fi authentication or connection problem",
      ['Network'], 'R18').

cause('C19', router_or_isp_problem,
      "Router or internet service problem",
      ['Network'], 'R19').

cause('C20', computer_network_config,
      "Computer-specific network configuration problem",
      ['Network'], 'R20').


% ---------------------------------------------------------
% 4. RULES
% diagnostic_rule(RuleID, Conditions, ConclusionCauseID).
%
% yes(SymptomID) means the answer must be yes.
% no(SymptomID) means the answer must explicitly be no.
% ---------------------------------------------------------

diagnostic_rule('R01', [yes('S01'), yes('S03'), no('S02')], 'C01').

diagnostic_rule('R02', [yes('S01'), yes('S02'), yes('S03')], 'C02').

diagnostic_rule('R03', [yes('S01'), yes('S14')], 'C03').

diagnostic_rule('R04', [yes('S01'), yes('S04')], 'C04').

diagnostic_rule('R05', [yes('S05'), yes('S06')], 'C05').

diagnostic_rule('R06', [yes('S07'), yes('S20')], 'C06').

diagnostic_rule('R07', [yes('S07'), no('S20')], 'C07').

diagnostic_rule('R08', [yes('S08')], 'C08').

diagnostic_rule('R09', [yes('S09'), yes('S11')], 'C09').

diagnostic_rule('R10', [yes('S10'), no('S12')], 'C10').

diagnostic_rule('R11', [yes('S10'), yes('S12')], 'C11').

diagnostic_rule('R12', [yes('S09'), yes('S21')], 'C12').

diagnostic_rule('R13', [yes('S13'), yes('S14'), no('S22')], 'C13').

diagnostic_rule('R14', [yes('S13'), yes('S15')], 'C14').

diagnostic_rule('R15', [yes('S13'), yes('S14'), yes('S22')], 'C15').

diagnostic_rule('R16', [yes('S13'), yes('S12')], 'C16').

diagnostic_rule('R17', [yes('S16')], 'C17').

diagnostic_rule('R18', [yes('S17')], 'C18').

diagnostic_rule('R19', [yes('S18'), yes('S19')], 'C19').

diagnostic_rule('R20', [yes('S18'), no('S19')], 'C20').


% ---------------------------------------------------------
% 5. SOLUTIONS
% solution(CauseID, RecommendedSolution).
% ---------------------------------------------------------

solution('C01',
         "Clean ventilation openings and remove dust safely.").

solution('C02',
         "Inspect the cooling fan and cooling system.").

solution('C03',
         "Identify resource-intensive processes and reduce unnecessary system load.").

solution('C04',
         "Stop intensive use, allow the computer to cool, and inspect the cooling system.").

solution('C05',
         "Check battery health and consider battery replacement if necessary.").

solution('C06',
         "Inspect the adapter, cable, and charging connection.").

solution('C07',
         "Check battery condition and have the charging circuit inspected.").

solution('C08',
         "Check the outlet, cable, adapter, and power supply.").

solution('C09',
         "Check RAM seating and run a memory diagnostic.").

solution('C10',
         "Check BIOS/UEFI boot order and boot configuration.").

solution('C11',
         "Check storage health and attempt operating-system repair.").

solution('C12',
         "Inspect display connections and graphics hardware; seek professional assistance if needed.").

solution('C13',
         "Identify processes consuming excessive CPU resources.").

solution('C14',
         "Close unnecessary applications and investigate memory usage.").

solution('C15',
         "Disable unnecessary startup and background applications.").

solution('C16',
         "Check system logs, available storage, and overall system health.").

solution('C17',
         "Enable Wi-Fi and check airplane mode.").

solution('C18',
         "Verify the Wi-Fi password and reconnect.").

solution('C19',
         "Restart the router and check the internet service.").

solution('C20',
         "Restart the network adapter, check IP configuration, and run network diagnostics.").


% ---------------------------------------------------------
% 6. RULE REASONS
% rule_reason(RuleID, Explanation).
% These explanations describe why each rule may suggest
% its associated cause. They are not certainty statements.
% ---------------------------------------------------------

rule_reason('R01',
            "The computer is unusually hot and airflow is weak, while the fan is not unusually loud. This pattern may indicate dust-blocked ventilation.").

rule_reason('R02',
            "The computer is unusually hot, the fan is unusually loud, and airflow is weak. This pattern may indicate a cooling fan malfunction.").

rule_reason('R03',
            "Unusual computer heat together with high CPU usage may indicate excessive system load.").

rule_reason('R04',
            "Unusual heat together with unexpected shutdowns may indicate a thermal shutdown risk.").

rule_reason('R05',
            "Fast battery drain together with the laptop turning off when unplugged may indicate battery degradation.").

rule_reason('R06',
            "The battery does not charge and the charger also fails with a compatible working device. This may indicate a charger problem.").

rule_reason('R07',
            "The battery does not charge, but the charger passes the known-good-device test. This may indicate a battery or charging circuit problem.").

rule_reason('R08',
            "No signs of power may indicate a power supply or power connection problem.").

rule_reason('R09',
            "The computer turns on with a blank screen and produces repeated startup beeps. This may indicate a RAM detection or memory problem.").

rule_reason('R10',
            "A boot error without frequent freezes or crashes may indicate a boot configuration problem.").

rule_reason('R11',
            "A boot error together with frequent freezes or crashes may indicate a storage device or operating system problem.").

rule_reason('R12',
            "The laptop screen is blank while an external monitor displays an image. This may indicate a display or graphics hardware problem.").

rule_reason('R13',
            "Slow performance and high CPU usage, without many background applications consuming resources, may indicate high CPU resource consumption.").

rule_reason('R14',
            "Slow performance together with insufficient available memory may indicate insufficient available RAM.").

rule_reason('R15',
            "Slow performance, high CPU usage, and many resource-intensive background applications may indicate background applications consuming resources.").

rule_reason('R16',
            "Slow performance together with frequent freezes or crashes may indicate general performance degradation.").

rule_reason('R17',
            "Disabled or unavailable Wi-Fi may indicate that the Wi-Fi adapter is disabled.").

rule_reason('R18',
            "Detectable Wi-Fi networks that the computer cannot connect to may indicate an authentication or connection problem.").

rule_reason('R19',
            "Wi-Fi is connected without internet access, and other devices also have no internet. This may indicate a router or internet service problem.").

rule_reason('R20',
            "Wi-Fi is connected without internet access, while other devices have internet. This may indicate a computer-specific network configuration problem.").


% =========================================================
% END OF KNOWLEDGE BASE
% =========================================================

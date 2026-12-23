with open("sample.log", "r") as file:

    line_count = 0
    error_count = 0
    warning_count = 0
    info_count = 0
    crit_count = 0

    errors_by_service = {}
    
    print("Error entries:")

    for line in file:
        line_count += 1
        if "ERROR" in line:
            error_count += 1
            service = line.split()[2]
            if service not in errors_by_service:
                errors_by_service[service] = 1
            else:
                errors_by_service[service] += 1
        if "WARN" in line:
            warning_count += 1
        if "INFO" in line:
            info_count += 1
        if "CRIT" in line:
            crit_count += 1

    for service, count in errors_by_service.items():
        print(f"{service.strip('[]')}: {count}")

print(f"Total lines: {line_count}")
print(f"Errors found: {error_count}")
print(f"Warnings found: {warning_count}")
print(f"INFO lines found: {info_count}")
print(f"CRIT lines found: {crit_count}")

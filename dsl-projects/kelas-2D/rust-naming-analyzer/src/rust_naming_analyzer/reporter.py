def format_report(config_name, files_checked, identifiers_checked, issues):
    lines = [f"Rust Naming Analyzer: {config_name}", f"File dianalisis: {files_checked}", f"Identifier diperiksa: {identifiers_checked}", f"Pelanggaran: {len(issues)}"]
    for issue in issues:
        item = issue.identifier
        lines.append(f"  {item.line}: {item.kind} '{item.name}' seharusnya mengikuti {issue.expected_style}.")
    if not issues:
        lines.append("Tidak ditemukan pelanggaran penamaan.")
    return "\n".join(lines)

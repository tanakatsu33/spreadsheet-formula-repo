"""Write the make.fun spreadsheet formula entry using only the standard library."""

from pathlib import Path

ENTRY = '''Monthly totals by person (Excel 365 / Google Sheets)
Paste into D2; keep D:E clear:
=LET(n,A2:A100,a,B2:B100,u,SORT(UNIQUE(FILTER(n,(n<>"")*ISNUMBER(a)))),HSTACK(u,MAP(u,LAMBDA(x,SUMIFS(a,n,x)))))

Example input (A1:B5):
Name | Amount
Ana  | 120
Bo   | 80
Ana  | 30
Bo   | paid
Result (D2:E3):
Ana | 150
Bo  | 80

When to use: replace repeated pivot-table cleanup with sorted person totals; filter the source to ONE month first. Blank names and non-numeric amounts are skipped.

Error checklist: match name/amount ranges and exclude headers; convert numeric text to real numbers ("paid" is ignored); fill missing amounts/names if needed. At least one named numeric row is required. Clear spill cells. Use semicolons instead of commas if your locale requires them.'''


def main() -> None:
    # Explicit checks remain active when Python runs with optimization enabled.
    if not ENTRY.strip():
        raise ValueError("Entry must not be empty")
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError("Entry must be 1-1000 characters")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    # Write exact UTF-8 bytes, without platform-dependent newline translation.
    output.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()

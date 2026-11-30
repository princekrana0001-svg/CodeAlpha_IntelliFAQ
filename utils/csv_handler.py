import csv
import io
from services.faq_service import create_faq

def import_faq_csv(file_storage):
    content = file_storage.stream.read().decode("utf-8-sig")
    reader = csv.DictReader(io.StringIO(content))
    required = {"question", "answer"}
    if not reader.fieldnames or not required.issubset(set(reader.fieldnames)):
        raise ValueError("CSV must contain question and answer columns.")
    count = 0
    for line_number, row in enumerate(reader, start=2):
        question = (row.get("question") or "").strip()
        answer = (row.get("answer") or "").strip()
        category = (row.get("category") or "General").strip() or "General"
        if not question and not answer:
            continue
        if not question or not answer:
            raise ValueError(f"Row {line_number}: both question and answer are required.")
        if len(question) > 500 or len(answer) > 3000:
            raise ValueError(f"Row {line_number}: question or answer exceeds the allowed length.")
        create_faq(question, answer, category)
        count += 1
    if count == 0:
        raise ValueError("No valid FAQ rows found in the CSV.")
    return count

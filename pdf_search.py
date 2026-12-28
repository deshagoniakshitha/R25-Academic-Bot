
from pypdf import PdfReader
import re

def search_pdf(question, top_k=4):
    reader = PdfReader("R25_Regulations.pdf")

    question_words = set(re.findall(r"\w+", question.lower()))

    results = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        page_words = set(re.findall(r"\w+", text.lower()))

        score = len(question_words & page_words)

        if score > 0:
            results.append((score, page_number, text))

    results.sort(reverse=True, key=lambda item: item[0])

    context = ""

    for score, page_number, text in results[:top_k]:
        context += f"\nPage {page_number}:\n{text}\n"

    return context
if __name__ == "__main__":
    question = input("Ask about R25: ")
    result = search_pdf(question)

    print("\nRelevant information from R25 PDF:\n")
    print(result)
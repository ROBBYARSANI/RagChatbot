from src.loader import load_pdf

docs = load_pdf(
    "data/dokumen.pdf"
)

print("Jumlah halaman:", len(docs))

for i in range(3):
    print("\n" + "=" * 50)
    print("HALAMAN", i + 1)
    print(docs[i].page_content[:1000])

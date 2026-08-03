import frappe
from frappe.query_builder import DocType

def custom_logic(doc, method):
    frappe.msgprint("Hook executed!")


@frappe.whitelist()
def library_document_api_demo():
    LibraryBook = DocType("Library Book")
    BookPublisher = DocType("Book Publisher")

    results = (
        frappe.qb.from_(LibraryBook)
        .join(BookPublisher)
        .on(LibraryBook.publisher == BookPublisher.name)
        .select(
            LibraryBook.name,
            LibraryBook.book_title,
            LibraryBook.publisher,
            LibraryBook.available_copies,
            BookPublisher.email,
        )
        .limit(5)
    ).run(as_dict=True)

    if results:
        doc = frappe.get_doc("Library Book", results[0]["name"])
        doc.librarian_notes = "Updated using Document API"
        doc.save()

    for row in results:
        frappe.db.set_value(
            "Library Book",
            row["name"],
            "custom_language",
            "English"
        )

    return results
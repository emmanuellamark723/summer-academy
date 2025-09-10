from docx import Document

# Create a new Word document
doc = Document()

# Add a title
doc.add_heading('My First Document', level=1)

# Add a paragraph
doc.add_paragraph('This is a sample paragraph created using Python.')

# Add a bullet list
doc.add_paragraph('Here is a bullet point:', style='List Bullet')
doc.add_paragraph('Another bullet point.', style='List Bullet')

# Save the document
doc.save('sample_document.docx')

print("Document created and saved as 'sample_document.docx'")

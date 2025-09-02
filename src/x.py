from docx import Document

document = Document()

document.add_heading('The REAL meaning of the universe')
document.add_heading('The role of dolphins', level=2)

paragraph = document.add_paragraph('Lorem ipsum dolor sit amet.')

prior_paragraph = paragraph.insert_paragraph_before('Lorem ipsum')


document.add_page_break()

document.save('../data/test.docx')
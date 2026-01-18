import pymupdf # imports the pymupdf library

doc = pymupdf.open("vanakkam-tamil.pdf") # open a document

for page in doc: # iterate the document pages
  pix = page.get_pixmap()  # render page to an image
  pix.save("page-%i.png" % page.number)  # store image as a PNG
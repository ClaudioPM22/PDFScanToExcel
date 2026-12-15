import pymupdf

doc = pymupdf.open("../documents/INCORPTEX.pdf")

for page_index in range(len(doc)):
    page = doc[page_index]
    image_list = page.get_images()

    if image_list:
        print(f"Page {page_index + 1} contains {len(image_list)} images.")
    else:
        print(f"Page {page_index + 1} does not contain any images.")
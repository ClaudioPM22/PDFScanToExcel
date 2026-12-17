from pathlib import Path
import pymupdf

documents_dir = Path("../documents")
names_file = [f.name for f in documents_dir.iterdir() if f.is_file()]

for i in range(len(names_file)):
    #print(names_file[i].split(".")[0])
    
    pdf_path = Path(f"../documents/{names_file[i]}")
    output_dir = Path(f"../temp/{names_file[i].split('.')[0]}_images")
    output_dir.mkdir(parents=True, exist_ok=True)

    doc = pymupdf.open(pdf_path)

    # 2. Cantidad de páginas
    num_pages = len(doc)
    print(f"Total de páginas: {num_pages}")

    for page_index, page in enumerate(doc):
        # 3. Dimensiones de cada página (en puntos y en pulgadas)
        rect = page.rect
        width_pt, height_pt = rect.width, rect.height
        width_in, height_in = width_pt / 72, height_pt / 72

        # 4. Renderizar a 400 DPI
        pix = page.get_pixmap(dpi=400)

        # 5. Guardar en temp/
        out_file = output_dir / f"page_{page_index + 1:03d}.png"
        pix.save(out_file)

        print(
            f"Página {page_index + 1}: "
            f"{width_pt:.1f} x {height_pt:.1f} pt "
            f"({width_in:.2f} x {height_in:.2f} in) -> "
            f"Imagen {pix.width} x {pix.height} px guardada en {out_file}"
        )
    doc.close()
    

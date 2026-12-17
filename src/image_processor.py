from pathlib import Path
import cv2

temp_dir = Path("../temp/")
print(f"Temp directory exists: {temp_dir.exists()}")

subdirs = [p for p in temp_dir.iterdir() if p.is_dir()]

for subdir in subdirs:
  image_files = sorted(
      p for p in subdir.iterdir() if p.is_file()
  ) 

  for file_path in image_files:
    print(file_path.resolve())
    img = cv2.imread(str(file_path))
    if img is None:
      raise FileNotFoundError(
          f"Image not found at the specified path: {file_path}"
      )

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    scale = 0.25
    preview = cv2.resize(
        gray,
        (int(gray.shape[1] * scale), int(gray.shape[0] * scale)),
        interpolation=cv2.INTER_AREA,
    )

    cv2.imshow("Preview", preview)
    # Press 'q' to quit the preview window
    key = cv2.waitKey(0) & 0xFF
    if key == ord("q"):
      cv2.destroyAllWindows()
      raise SystemExit

cv2.destroyAllWindows()
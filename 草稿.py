from PIL import Image

# 打开TIF文件
tif_path = "IMG_3100.TIF"
img = Image.open(tif_path)

# 保存为PNG
png_path = "IMG_3100.png"
img.save(png_path, format="PNG", lossless=True)

print(f"转换完成: {png_path}")

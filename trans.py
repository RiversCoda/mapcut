# 数据标注之后处理程序
# 数据通过画图软件直接使用颜色标注，画图时候，画笔边界会有一些模糊（颜色插值），生成数据集时，需要将不同颜色准确映射为不同的类别，所以需要对模糊颜色找欧氏距离最近的颜色，然后替换为该颜色
import cv2
import numpy as np

# 读取图像
img = cv2.imread('IMG_3100.png')

# 转换颜色通道 BGR -> RGB
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# 确保数据类型一致
img = img.astype(np.float32)

# 定义五种颜色 (RGB)
colors = np.array([
    [255, 0, 0],  # 红色
    [0, 255, 0],  # 绿色
    [0, 0, 255],  # 蓝色
    [0, 0, 0],    # 黑色
    [255, 255, 255]  # 白色
], dtype=np.float32)

# 计算每个像素与五种颜色的欧式距离
distances = np.linalg.norm(img[:, :, None] - colors, axis=3)

# 找到最接近的颜色索引
min_color_indices = np.argmin(distances, axis=2)

# 替换为最接近的颜色
img_processed = colors[min_color_indices].astype(np.uint8)

# 转换回 BGR 以便 OpenCV 保存
img_processed = cv2.cvtColor(img_processed, cv2.COLOR_RGB2BGR)

# 保存图像
cv2.imwrite('output.png', img_processed)

print ("转换完成: output.png")
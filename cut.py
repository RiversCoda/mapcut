import cv2
import numpy as np
import os

# 输入输出路径
input_file = 'label.png'
output_dir = 'output_crops'
WINDOW_SIZE = 512 # 裁剪窗口大小
STEP = 128 # 步长

def crop_image(input_file, output_dir, crop_size=512, step=512):
    # 读取输入的TIFF文件
    img = cv2.imread(input_file, cv2.IMREAD_UNCHANGED)
    if img is None:
        print(f"无法打开文件 {input_file}")
        return

    # 获取影像的宽度和高度
    height, width = img.shape[:2]

    # 计算行列的最大值
    max_row = (height - crop_size) // step + 1
    max_col = (width - crop_size) // step + 1

    # 创建输出目录
    os.makedirs(output_dir, exist_ok=True)

    # 裁剪影像
    for row in range(max_row):
        for col in range(max_col):
            x_off = col * step
            y_off = row * step

            # 裁剪图像
            crop = img[y_off:y_off + crop_size, x_off:x_off + crop_size]

            # 保存裁剪的图像
            output_file = os.path.join(output_dir, f"crop_{row}_{col}.tif")
            cv2.imwrite(output_file, crop)

    print("裁剪完成")

# 使用示例

crop_image(input_file, output_dir, crop_size=WINDOW_SIZE, step=STEP)

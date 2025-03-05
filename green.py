import cv2
import numpy as np

# IO Path
INPUT_IMG_PATH = 'stitched_image.png'
OUTPUT_IMG_PATH = 'green_label.png'

# 设定绿色的范围 (HSL颜色空间):按照固定色相范围、色相宽度、饱和度范围和亮度范围来定义绿色
hue_center_T = 66  # 色相中心点
hue_center = 100 - hue_center_T
hue_width = 26.7  # 色相宽度
saturation_range = [10, 255]  # 饱和度范围
lightness_range = [24, 180] # 亮度范围

def process_image(input_image_path, output_image_path, hue_center, hue_width, saturation_range, lightness_range):
    # 读取图像
    image = cv2.imread(input_image_path, cv2.IMREAD_UNCHANGED)

    # 输出图像形状，包含高度、宽度和通道数
    print(f'图像形状: {image.shape}')

    # 转换为HSL颜色空间
    hsl_image = cv2.cvtColor(image, cv2.COLOR_RGB2HLS)

    # 输出图像测试
    test_image = cv2.cvtColor(hsl_image, cv2.COLOR_HLS2RGB)
    cv2.imwrite('test_image.png', test_image)

    # 计算色相范围
    hue_lower = (hue_center - hue_width / 2) / 100 * 180
    hue_upper = (hue_center + hue_width / 2) / 100 * 180
    print(f'色相范围[{hue_lower}, {hue_upper}]')

    # 计算亮度范围
    lightness_range_lower = lightness_range[0]
    lightness_range_upper = lightness_range[1]
    print(f'亮度范围[{lightness_range_lower}, {lightness_range_upper}]')

    # 创建绿色遮罩
    lower_bound = np.array([hue_lower, lightness_range_lower, saturation_range[0]])
    upper_bound = np.array([hue_upper, lightness_range_upper, saturation_range[1]])
    mask = cv2.inRange(hsl_image, lower_bound, upper_bound)

    # 创建输出图像，初始化为透明
    output_image = np.zeros((image.shape[0], image.shape[1], 4), dtype=np.uint8)

    # 将原图中绿色的部分变为(0, 255, 0)并保持透明度
    green_color = [0, 255, 0, 255]  # RGBA中的绿色
    output_image[:, :, 0] = np.where(mask, green_color[0], 0)  # R通道
    output_image[:, :, 1] = np.where(mask, green_color[1], 0)  # G通道
    output_image[:, :, 2] = np.where(mask, green_color[2], 0)  # B通道
    output_image[:, :, 3] = np.where(mask, green_color[3], 0)  # Alpha通道：透明度通道


    # 保存输出图像为PNG格式
    cv2.imwrite(output_image_path, output_image)



# 输入和输出图片路径
input_image_path = INPUT_IMG_PATH
output_image_path = OUTPUT_IMG_PATH

# 处理图片
process_image(input_image_path, output_image_path, hue_center, hue_width, saturation_range, lightness_range)

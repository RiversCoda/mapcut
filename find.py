
'''
这段代码没有实际处理图像的功能，是用于分析数据分布，为自动给标记绿色程序的阈值提供参考。
这段代码的核心工作是：
1. 将图像转为HLS空间；
2. 筛除近似白色的像素，对它们的亮度和饱和度置零；
3. 在排除这些白色区域后，统计剩余像素在色相 (H)、亮度 (L) 和饱和度 (S) 这三个维度上的最小值和最大值，并返回这些范围。

通过这种方法，可以快速得到图像中非白色像素的HLS范围，为后续颜色检测、图像分割等任务提供参考或阈值。
'''
import cv2


# 输入路径
INPUT_PIC = "stitched_image.png"

def get_hls_limits(image_path):
    # 读取图像
    img = cv2.imread(image_path)

    # 输出图像形状，包含高度、宽度和通道数

    print(f'图像形状: {img.shape}')

    # 将图像转换为HLS颜色空间
    hls_img = cv2.cvtColor(img, cv2.COLOR_BGR2HLS)
    
    # 分别提取H、L、S三个通道
    h_channel, l_channel, s_channel = cv2.split(hls_img)

    # 找到白色像素的掩码
    white_mask = cv2.inRange(img, (240, 240, 240), (255, 255, 255))

    # 将白色像素对应位置的掩码设置为0
    l_channel[white_mask != 0] = 0
    s_channel[white_mask != 0] = 0
    
    # 计算每个通道的上下限
    h_min, h_max = h_channel[h_channel > 0].min(), h_channel.max()
    l_min, l_max = l_channel[l_channel > 0].min(), l_channel.max()
    s_min, s_max = s_channel[s_channel > 0].min(), s_channel.max()
    
    return (h_min, h_max), (l_min, l_max), (s_min, s_max)

if __name__ == "__main__":
    # 图片路径
    image_path = INPUT_PIC

    print(f"input picture path: {image_path}")
    (h_min, h_max), (l_min, l_max), (s_min, s_max) = get_hls_limits(image_path)
    
    print(f"色相上下限: ({h_min}, {h_max})")
    print(f"饱和度上下限: ({s_min}, {s_max})")
    print(f"亮度上下限: ({l_min}, {l_max})")
    print()

# 输出结果
'''
图像形状: (4352, 7936, 3) # 高度、宽度、通道数（RGB三个颜色各一个通道）
色相上下限: (1, 180)
饱和度上下限: (2, 255)
亮度上下限: (6, 247)
'''
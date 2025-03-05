# 通过api下载原始、整张卫星图
# api来源：天地图、需要注册并获取个人api（我自己弄了，代码里就是我自己的api，不过你也不急着去弄个你的新的无所谓，大概知道api哪来的就行）

import math
import requests
from PIL import Image
from io import BytesIO

# 配置参数
import os

API_KEY = os.environ["TIANDITU_API_KEY"]
if not API_KEY.strip():
    raise ValueError("TIANDITU_API_KEY must not be empty")
BASE_URL = 'https://t0.tianditu.gov.cn/img_w/wmts'
ZOOM = 18  # 缩放级别
TILE_SIZE = 256  # 瓦片大小

# 经纬度范围（输出的整张图片的经纬度范围）
LON_MIN = 120.09773121578978
LAT_MIN = 36.00951561358206
LON_MAX = 120.13944515774534
LAT_MAX = 35.99209142840619

# 经纬度转换为瓦片行列号（卫星图瓦片
def lonlat_to_tile(lon, lat, zoom):
    n = 2.0 ** zoom
    xtile = int((lon + 180.0) / 360.0 * n)
    ytile = int((1.0 - math.log(math.tan(math.radians(lat)) + (1 / math.cos(math.radians(lat)))) / math.pi) / 2.0 * n)
    return xtile, ytile

# 下载单个瓦片的参数
def download_tile(xtile, ytile, zoom, api_key):
    params = {
        'SERVICE': 'WMTS',
        'REQUEST': 'GetTile',
        'VERSION': '1.0.0',
        'LAYER': 'img',
        'STYLE': 'default',
        'TILEMATRIXSET': 'w',
        'FORMAT': 'tiles',
        'TILEMATRIX': str(zoom),
        'TILEROW': str(ytile),
        'TILECOL': str(xtile),
        'tk': api_key
    }
    response = requests.get(BASE_URL, params=params)
    if response.status_code == 200:
        return Image.open(BytesIO(response.content))
    else:
        print(f'下载失败，状态码: {response.status_code}')
        return None

# 拼接图像
def stitch_tiles(lon_min, lat_min, lon_max, lat_max, zoom, tile_size, api_key):
    xtile_min, ytile_min = lonlat_to_tile(lon_min, lat_min, zoom)
    xtile_max, ytile_max = lonlat_to_tile(lon_max, lat_max, zoom)

    width = (xtile_max - xtile_min + 1) * tile_size
    height = (ytile_max - ytile_min + 1) * tile_size
    image = Image.new('RGB', (width, height))

    for x in range(xtile_min, xtile_max + 1):
        for y in range(ytile_min, ytile_max + 1):
            tile = download_tile(x, y, zoom, api_key)
            if tile:
                image.paste(tile, ((x - xtile_min) * tile_size, (y - ytile_min) * tile_size))

    return image

# 获取并保存图像
stitched_image = stitch_tiles(LON_MIN, LAT_MIN, LON_MAX, LAT_MAX, ZOOM, TILE_SIZE, API_KEY)
if stitched_image:
    stitched_image.save('stitched_image.png')
    stitched_image.show()
    print('图像已成功下载并保存为stitched_image.png')

import math

width = 200
height = 80


tile_size = math.gcd(width, height)

print("타일의 한 변의 사이즈:", tile_size)

print(f"총 타일의 갯수:{width/tile_size * height/tile_size:.0f}개")
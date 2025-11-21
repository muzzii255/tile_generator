import math

D2R = math.pi / 180

def point_to_tile_frac(lon, lat, z):
    sin = math.sin(lat * D2R)
    z2 = pow(2, z)
    x = int(z2 * (lon / 360 + 0.5))
    y = int(z2 * (0.5 - 0.25 * math.log((1 + sin) / (1 - sin)) / math.pi))

    if x == z2:
        x = z2 - 1
    if y == z2:
        y = z2 - 1

    return [x, y, z]


class TileGenerator:
    def __init__(self, zoom, bbox=None, options=None):
        self.zoom = zoom
        self.bbox = bbox or [-180, -85, 180, 85]
        self.options = options or {}

        sw = point_to_tile_frac(self.bbox[0], self.bbox[1], zoom)
        ne = point_to_tile_frac(self.bbox[2], self.bbox[3], zoom)

        self.start_x = sw[0]
        self.end_x = ne[0]
        self.start_y = ne[1]
        self.end_y = sw[1]

        self.curr_x = self.start_x - 1
        self.curr_y = self.start_y

    def next_value(self):
        self.curr_x += 1
        if self.curr_x > self.end_x:
            self.curr_x = self.start_x
            self.curr_y += 1

        if self.curr_y > self.end_y:
            return None

        return [self.curr_x, self.curr_y, self.zoom]

    def __iter__(self):
        return self

    def __next__(self):
        next_val = self.next_value()
        if next_val is None:
            raise StopIteration
        return next_val


def tile_generator(zoom, bbox=None, options=None):
    return TileGenerator(zoom, bbox, options)


# if __name__ == "__main__":
#     tiles = []

#     # Your bounding box
#     #
#     # bbox = [151.85, -24.26, 151.94, -24.18]
#     # bbox = [151.85173469155995, -24.260050303239158, 151.9485635275009, -24.18886429598113]
#     # bbox = [151.6, -24.3, 151.9, -24.0]
#     bbox = [147.07078754148586,  -41.45326301818621, 147.19069445851417,-41.36333098181376]
#     zoom = 13

#     gen = tile_generator(zoom, bbox)
#     for tile in gen:
#         tiles.append(tile)

#     print(f"Generated {len(tiles)} tiles at zoom level {zoom}")
#     print(f"Tiles: {tiles}")

#     x_coords = [t[0] for t in tiles]
#     y_coords = [t[1] for t in tiles]
#     print(f"\nX range: {min(x_coords)} to {max(x_coords)}")
#     print(f"Y range: {min(y_coords)} to {max(y_coords)}")

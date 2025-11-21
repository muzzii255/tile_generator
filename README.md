# Python Tile Generator

A Python script for generating slippy map tile coordinates from a bounding box and zoom level. This script is python version of the Mapbox Tile Generator [tile-generator](https://github.com/mapbox/tile-generator) library.

## Description

This tool provides a generator that yields the XYZ tile coordinates (also known as slippy map tiles) that cover a given geographic bounding box for a specific zoom level. It is useful for applications where you need to calculate which tiles are required to cover a certain area without needing to render the tiles themselves.

## Requirements

This script uses the standard Python `math` library and has no external dependencies.

## Usage

The primary function is `tile_generator`, which takes a zoom level and an optional bounding box. It returns an iterator that you can loop through to get all the tile coordinates.

### Basic Example

Import the `tile_generator` function and use it to get tile coordinates for a specific area and zoom level.

```python
from main import tile_generator

# Define a bounding box [min_longitude, min_latitude, max_longitude, max_latitude]
bbox = [147.07, -41.46, 147.20, -41.36]
zoom = 13

# Create the generator
tiles = tile_generator(zoom=zoom, bbox=bbox)

# Iterate through the tiles
for tile in tiles:
    x, y, z = tile
    print(f"Tile found: z={z}, x={x}, y={y}")

# The generator can also be converted to a list
# tile_list = list(tiles)
# print(f"Generated {len(tile_list)} tiles.")
```

### `tile_generator(zoom, bbox=None, options=None)`

-   `zoom` (required): An integer representing the map zoom level.
-   `bbox` (optional): A list of four numbers representing the bounding box `[west, south, east, north]`. If not provided, it defaults to the entire world.
-   `options` (optional): A dictionary for future options. Not currently used.

Returns a `TileGenerator` instance, which is an iterable object. Each iteration returns a list `[x, y, z]`.

## How It Works

The script uses the standard Web Mercator tile numbering formula to convert geographic coordinates (longitude, latitude) into tile coordinates (x, y) for a given zoom level `z`. It calculates the tile range required to cover the input bounding box and yields each tile coordinate within that range.

## License

This project is open-source and available under the MIT License.

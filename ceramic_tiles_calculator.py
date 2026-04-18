import numpy as np

print("Project: Calculating the number of ceramic tiles for a room")
print("---------------------------------------------------------------")

room_area = float(input("Enter the room space(m²):\n"))
print(f"\nRoom area: {room_area} m²")

if room_area <=0:
    print("Error: The room area must be a positive number.")
else:
    side_room = np.sqrt(room_area)
    print(f"Approximate side length of the room: {side_room:.2f} m")

    area_tile = float(input("\nEnter the area of each ceramic tile(m²):\n"))
    print(f"\nArea of a single ceramic tile: {area_tile} m² ")

    if area_tile <=0:
        print("Error: The tile area must be a positive number.")
    else:
        num_tiles = int(np.ceil(room_area / area_tile))
        print(f"Number of tiles required (no extras): {num_tiles} pieces")
        
        percentage_increase = 0.10
        num_tiles_increase =int(np.ceil(num_tiles * (1 + percentage_increase)))
        print(f"Number of tiles with a 10% increase: {num_tiles_increase} tiles")



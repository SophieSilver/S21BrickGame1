import os
from statistics import mean
from PIL import Image

def into_c_array_decl(pixels: list[list[bool]]) -> str:
    s = ["    {\n"]

    for i, row in enumerate(pixels):
        if i != 0:
            s.append(",\n")

        s.append("        { ")
        for j, pixel in enumerate(row):
            if j != 0:
                s.append(", ")
            s.append("1" if pixel else "0")

        s.append(" }")
    
    s.append("\n    }")

    return "".join(s)

def into_pixels(im: Image.Image) -> list[list[bool]]:
    data: list[tuple[int, int, int]] = list(im.getdata())

    if im.size != (40, 30):
        raise ValueError()
    
    output: list[list[bool]] = []

    for i, p in enumerate(data):
        y = i // 40

        value = mean(p) >= (255 * 0.5)

        if len(output) <= y:
            output.append([])

        output[-1].append(value)

    return output

def pixel_array_from_file(filename: str) -> str:
    with Image.open(f"../frames/{filename}") as im:
        pixels = into_pixels(im)
        return into_c_array_decl(pixels)

def main():
    # with Image.open("../frames/apple00119.bmp") as im:
    #     pixels = into_pixels(im)
    #     print(into_c_array_decl(pixels))
    frame_files = os.listdir("../frames")
    frame_files.sort()

    with open("output.generated-c", "w") as f:
        f.write("unsigned char bad_apple_frames[][30][40] = {\n")

        for i, filename in enumerate(frame_files):
            if i != 0:
                f.write(",\n")
            
            print(f"processing {filename}...")
            arr = pixel_array_from_file(filename)

            f.write(arr)
            
            pass
        
        f.write("\n};\n")


if __name__ == "__main__":
    main()

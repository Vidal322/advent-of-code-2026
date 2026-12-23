def get_smallest_instructions(barcode):
    for i in range(1, len(barcode)):
        map = {}
        for j, letter in enumerate(barcode):
            mod_index = j % i
            if not mod_index in map or map[mod_index] == "?":
                map[mod_index] = letter

            if map[mod_index] != letter and letter != "?":
                break
            if j == len(barcode) - 1:
                return i

    return len(barcode)


def main():
    total = 0
    with open("input.txt") as f:
        barcodes = f.read().splitlines()

    for b in barcodes:
        total += get_smallest_instructions(b)

    big_barcode = "".join(barcodes)
    print(f"results 1: {get_smallest_instructions(big_barcode)}")
    # print(total)


if __name__ == "__main__":
    main()

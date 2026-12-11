type Pos = tuple[int, int]
type Region = list[list[str]]


def parse_regions(lines: list[str]) -> list[Region]:
    regions = []
    curr_region = []
    for line in lines:
        if not line:
            regions.append(curr_region)
            curr_region = []
        else:
            curr_region.append(list(line))
    regions.append(curr_region)
    return regions

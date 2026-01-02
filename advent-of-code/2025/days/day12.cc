#include "day12.hh"

#include "absl/log/log.h"
#include "absl/status/status.h"
#include "absl/status/statusor.h"
#include "absl/strings/numbers.h"
#include "absl/strings/str_cat.h"
#include "absl/strings/str_split.h"

namespace day12 {

struct Region {
  int width;
  int height;
  std::vector<int> quantities;
};

absl::StatusOr<std::vector<Region>> ParseRegions(
    const std::vector<std::string>& lines) {
  std::vector<Region> result = {};
  for (int i = 30; i < std::ssize(lines); i++) {
    std::string_view line = lines[i];
    std::vector<std::string_view> split =
        absl::StrSplit(line, absl::ByAsciiWhitespace());

    std::vector<std::string_view> dimensions_split =
        absl::StrSplit(split[0], "x");
    std::string_view width_str = dimensions_split[0];
    std::string_view height_str =
        dimensions_split[1].substr(0, dimensions_split[1].size() - 1);
    int width;
    int height;
    if (!absl::SimpleAtoi(width_str, &width)) {
      return absl::InvalidArgumentError(
          absl::StrCat("Failed to parse string into int: ", width_str));
    }
    if (!absl::SimpleAtoi(height_str, &height)) {
      return absl::InvalidArgumentError(
          absl::StrCat("Failed to parse string into int: ", height_str));
    }

    std::vector<int> quantities = {};
    for (int i = 1; i < std::ssize(split); i++) {
      std::string_view quantity_str = split[i];
      int quantity;
      if (!absl::SimpleAtoi(quantity_str, &quantity)) {
        return absl::InvalidArgumentError(
            absl::StrCat("Failed to parse string into int: ", quantity_str));
      }
      quantities.push_back(quantity);
    }

    result.push_back(Region{
        .width = width, .height = height, .quantities = std::move(quantities)});
  }

  return result;
}

absl::Status PartOne(std::vector<std::string> lines) {
  absl::StatusOr<std::vector<Region>> parse_regions_result =
      ParseRegions(lines);
  if (!parse_regions_result.ok()) {
    return parse_regions_result.status();
  }
  std::vector<Region> regions = *std::move(parse_regions_result);

  int result = 0;
  for (const auto& region : regions) {
    int total_quantity = 0;
    for (int quantity : region.quantities) {
      total_quantity += quantity;
    }
    if ((region.width / 3) * (region.height / 3) >= total_quantity) {
      result += 1;
    }
  }

  // answer: 437
  LOG(INFO) << result;

  return absl::OkStatus();
}

absl::Status PartTwo(std::vector<std::string> lines) {
  (void)lines;
  LOG(WARNING) << "Part 2 isn't implemented.";
  return absl::UnimplementedError("Part 2 isn't implemented.");
}

}  // namespace day12

#include "day11.hh"

#include "absl/container/flat_hash_map.h"
#include "absl/log/log.h"
#include "absl/status/status.h"
#include "absl/status/statusor.h"
#include "absl/strings/str_split.h"

namespace day11 {

using Graph = absl::flat_hash_map<std::string, std::vector<std::string>>;

absl::StatusOr<Graph> ParseGraph(const std::vector<std::string>& lines) {
  absl::flat_hash_map<std::string, std::vector<std::string>> result;
  for (const auto& line : lines) {
    std::vector<std::string> split =
        absl::StrSplit(line, absl::ByAsciiWhitespace());
    std::string device = split[0].substr(0, split[0].size() - 1);
    std::vector<std::string> neighbors = {};
    for (const auto& neighbor : std::span{split}.subspan(1)) {
      neighbors.push_back(std::move(neighbor));
    }
    result.insert({device, neighbors});
  }
  return result;
}

absl::Status PartOne(std::vector<std::string> lines) {
  absl::StatusOr<Graph> parse_graph_result = ParseGraph(lines);
  if (!parse_graph_result.ok()) {
    return parse_graph_result.status();
  }
  Graph graph = *std::move(parse_graph_result);

  std::function<int(std::string_view)> dfs = [&dfs,
                                              &graph](std::string_view curr) {
    if (curr == "out") {
      return 1;
    }
    int result = 0;
    for (const auto& neighbor : graph.at(curr)) {
      result += dfs(neighbor);
    }
    return result;
  };

  int result = dfs("you");

  // answer: 643
  LOG(INFO) << result;

  return absl::OkStatus();
}

absl::Status PartTwo(std::vector<std::string> lines) {
  absl::StatusOr<Graph> parse_graph_result = ParseGraph(lines);
  if (!parse_graph_result.ok()) {
    return parse_graph_result.status();
  }
  Graph graph = *std::move(parse_graph_result);

  absl::flat_hash_map<std::tuple<std::string, bool, bool>, int64_t> cache;
  std::function<int64_t(std::string, bool, bool)> dfs =
      [&dfs, &graph, &cache](std::string curr, bool seen_dac, bool seen_fft) {
        auto key = std::tuple{curr, seen_dac, seen_fft};
        if (auto it = cache.find(key); it != cache.end()) {
          return it->second;
        }
        if (curr == "out") {
          return seen_dac && seen_fft ? int64_t{1} : int64_t{0};
        }
        int64_t result = 0;
        for (const auto& neighbor : graph.at(curr)) {
          result += dfs(neighbor, seen_dac || neighbor == "dac",
                        seen_fft || neighbor == "fft");
        }
        return cache[key] = result;
      };

  int64_t result = dfs("svr", false, false);

  // answer: 417190406827152
  LOG(INFO) << result;

  return absl::OkStatus();
}

}  // namespace day11

#include "day10.hh"

#include "absl/container/flat_hash_map.h"
#include "absl/container/flat_hash_set.h"
#include "absl/log/log.h"
#include "absl/status/status.h"
#include "absl/status/statusor.h"
#include "absl/strings/numbers.h"
#include "absl/strings/str_cat.h"
#include "absl/strings/str_split.h"

namespace day10 {

using Lights = std::vector<bool>;
using Button = std::vector<bool>;
using JoltageRequirements = std::vector<int>;

struct Machine {
  Lights lights;
  std::vector<Button> buttons;
  JoltageRequirements joltage_requirements;
};

absl::StatusOr<std::vector<Machine>> ParseMachines(
    const std::vector<std::string>& lines) {
  std::vector<Machine> result = {};
  for (const auto& line : lines) {
    std::vector<std::string_view> split =
        absl::StrSplit(line, absl::ByAsciiWhitespace());

    Lights lights = {};
    std::string_view lights_str = split[0];
    for (const auto& c : lights_str.substr(1, lights_str.size() - 2)) {
      lights.push_back(c == '#');
    }

    std::vector<Button> buttons = {};
    for (const auto& schematic_str :
         std::span{split}.subspan(1, split.size() - 2)) {
      Button button = std::vector<bool>(lights.size(), false);
      std::vector<std::string_view> schematic_split = absl::StrSplit(
          schematic_str.substr(1, schematic_str.size() - 2), ",");
      int i;
      for (const auto& wiring_button_str : schematic_split) {
        if (!absl::SimpleAtoi(wiring_button_str, &i)) {
          return absl::InvalidArgumentError(absl::StrCat(
              "Failed to parse string into int: ", wiring_button_str));
        }
        button[i] = true;
      }
      buttons.push_back(button);
    }

    std::vector<int> joltage_requirements = {};
    int i;
    std::string_view joltage_requirements_str = split[split.size() - 1];
    for (const auto& joltage_str :
         absl::StrSplit(joltage_requirements_str.substr(
                            1, joltage_requirements_str.size() - 2),
                        ",")) {
      if (!absl::SimpleAtoi(joltage_str, &i)) {
        return absl::InvalidArgumentError(
            absl::StrCat("Failed to parse string into int: ", joltage_str));
      }
      joltage_requirements.push_back(i);
    }

    result.push_back(Machine{.lights = lights,
                             .buttons = buttons,
                             .joltage_requirements = joltage_requirements});
  }

  return result;
}

void ToggleLights(Lights& lights, const Button& b) {
  for (int i = 0; i < std::ssize(lights); ++i) {
    if (b[i]) {
      lights[i] = !lights[i];
    }
  }
}

std::vector<std::vector<Button>> ButtonCombinations(
    const std::vector<Button>& buttons, int length) {
  std::vector<std::vector<Button>> result;
  int n = buttons.size();
  if (length > n) {
    return result;
  }
  auto bitmask = std::vector<bool>(n, false);
  std::fill(bitmask.begin(), bitmask.begin() + length, true);
  do {
    std::vector<Button> comb = {};
    for (int i = 0; i < n; i++) {
      if (bitmask[i]) {
        comb.push_back(std::move(buttons[i]));
      }
    }
    result.push_back(std::move(comb));
  } while (std::prev_permutation(bitmask.begin(), bitmask.end()));
  return result;
}

absl::flat_hash_map<Lights, std::vector<std::vector<Button>>> ReachableLights(
    const Machine& m) {
  absl::flat_hash_map<Lights, std::vector<std::vector<Button>>> result;
  for (int length = 0; length < std::ssize(m.buttons) + 1; length++) {
    for (const auto& comb : ButtonCombinations(m.buttons, length)) {
      Lights curr = Lights(std::ssize(m.lights), false);
      for (const auto& b : comb) {
        ToggleLights(curr, b);
      }
      result[std::move(curr)].push_back(std::move(comb));
    }
  }
  return result;
}

int64_t min_joltage_presses(JoltageRequirements jr, const Machine& m) {
  absl::flat_hash_map<JoltageRequirements, int64_t> cache = {};
  absl::flat_hash_map<Lights, std::vector<std::vector<Button>>>
      reachable_lights = ReachableLights(m);

  std::function<int64_t(JoltageRequirements)> f =
      [&f, &cache, &reachable_lights](JoltageRequirements jr) {
        if (auto it = cache.find(jr); it != cache.end()) {
          return it->second;
        }
        if (std::all_of(jr.begin(), jr.end(), [](int i) { return i == 0; })) {
          return cache[jr] = 0;
        }
        int64_t result = INT64_MAX;
        if (std::any_of(jr.begin(), jr.end(), [](int i) { return i < 0; })) {
          return cache[jr] = result;
        }

        Lights target = Lights(jr.size());
        for (int i = 0; i < std::ssize(jr); i++) {
          target[i] = jr[i] % 2 == 1;
        }
        auto it = reachable_lights.find(target);
        if (it == reachable_lights.end()) {
          return cache[jr] = result;
        }
        for (const auto& button_presses : it->second) {
          JoltageRequirements after_joltage = jr;
          for (const auto& b : button_presses) {
            for (int i = 0; i < std::ssize(b); i++) {
              if (b[i]) {
                after_joltage[i] -= 1;
              }
            }
          }
          for (int i = 0; i < std::ssize(after_joltage); i++) {
            after_joltage[i] /= 2;
          }
          // Avoid integer overflow.
          int64_t res = f(after_joltage);
          if (res != INT64_MAX) {
            result = std::min(result, std::ssize(button_presses) + (2 * res));
          }
        }

        return cache[jr] = result;
      };

  return f(jr);
}

absl::Status PartOne(std::vector<std::string> lines) {
  absl::StatusOr<std::vector<Machine>> parse_machines_result =
      ParseMachines(lines);
  if (!parse_machines_result.ok()) {
    return parse_machines_result.status();
  }
  std::vector<Machine> machines = *std::move(parse_machines_result);

  struct QueueElement {
    Lights lights;
    int flips;
  };

  int result = 0;
  for (const auto& m : machines) {
    Lights target = std::vector<bool>(m.lights.size(), false);
    absl::flat_hash_set<Lights> seen;
    std::deque<QueueElement> q = {QueueElement{m.lights, 0}};
    while (!q.empty()) {
      QueueElement curr = q.front();
      q.pop_front();
      if (curr.lights == target) {
        result += curr.flips;
        break;
      }
      // We've encountered a previous pattern (dead end).
      if (seen.contains(curr.lights)) {
        continue;
      }
      seen.insert(curr.lights);
      for (const auto& b : m.buttons) {
        Lights next = curr.lights;
        ToggleLights(next, b);
        q.push_back(QueueElement{std::move(next), curr.flips + 1});
      }
    }
  }

  // answer: 390
  LOG(INFO) << result;

  return absl::OkStatus();
}

absl::Status PartTwo(std::vector<std::string> lines) {
  absl::StatusOr<std::vector<Machine>> parse_machines_result =
      ParseMachines(lines);
  if (!parse_machines_result.ok()) {
    return parse_machines_result.status();
  }
  std::vector<Machine> machines = *std::move(parse_machines_result);

  int64_t result = 0;
  for (const auto& m : machines) {
    result += min_joltage_presses(m.joltage_requirements, m);
  }

  // answer: 14677
  LOG(INFO) << result;

  return absl::OkStatus();
}

}  // namespace day10

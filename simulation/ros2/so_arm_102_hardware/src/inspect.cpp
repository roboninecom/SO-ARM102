#include <iostream>

#include "sts_bus.hpp"

int main(int argc, char** argv) {
  if (argc != 2) {
    std::cerr << "usage: inspect PORT\n";
    return 2;
  }
  try {
    so102::Bus bus;
    bus.open(argv[1]);
    std::cout << "id model_number present_count saved_min saved_max torque\n";
    for (int id = 1; id <= 6; ++id) {
      auto table = bus.read(id, 3, 10);
      auto state = bus.read(id, 40, 18);
      std::cout << id << ' ' << so102::word(table, 0) << ' ' << so102::word(state, 16) << ' '
                << so102::word(table, 6) << ' ' << so102::word(table, 8) << ' ' << int(state[0])
                << '\n';
    }
  } catch (const std::exception& error) {
    std::cerr << error.what() << '\n';
    return 1;
  }
}

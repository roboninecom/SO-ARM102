#pragma once
#include <chrono>
#include <cstdint>
#include <string>
#include <vector>

namespace so102 {
using Bytes = std::vector<uint8_t>;
using Clock = std::chrono::steady_clock;

inline unsigned word(const Bytes& bytes, size_t offset) {
  return unsigned(bytes.at(offset)) | (unsigned(bytes.at(offset + 1)) << 8);
}
inline void append16(Bytes& bytes, unsigned value) {
  bytes.push_back(value & 255);
  bytes.push_back((value >> 8) & 255);
}

class Bus {
 public:
  Bus() = default;
  Bus(const Bus&) = delete;
  Bus& operator=(const Bus&) = delete;
  ~Bus();
  void open(const std::string& port);
  void close();
  Bytes read(uint8_t id, uint8_t address, uint8_t length, bool extension = false);
  void write_extension(uint8_t id, uint8_t selector, const Bytes& data);
  void broadcast(uint8_t instruction, const Bytes& parameters);

 private:
  int fd_ = -1;
  void transfer(uint8_t* data, size_t length, bool writing, Clock::time_point deadline);
  Bytes request(uint8_t id, uint8_t instruction, const Bytes& parameters, size_t response_size);
};
}  // namespace so102

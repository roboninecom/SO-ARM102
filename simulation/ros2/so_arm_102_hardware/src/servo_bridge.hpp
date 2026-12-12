#pragma once

#include <sys/types.h>
#include <nlohmann/json_fwd.hpp>

#include <string>

namespace so102 {
class ServoBridge {
 public:
  ServoBridge() = default;
  ServoBridge(const ServoBridge&) = delete;
  ServoBridge& operator=(const ServoBridge&) = delete;
  ~ServoBridge();
  void start(const std::string& script, const std::string& port, bool writable,
             const std::string& calibration);
  void close();
  nlohmann::json request(const std::string& command, int timeout_ms);

 private:
  int socket_ = -1;
  pid_t child_ = -1;
};
}  // namespace so102

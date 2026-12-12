#pragma once

#include <sys/types.h>
#include <yaml-cpp/yaml.h>

#include <string>

namespace so102 {
class FeedbackBridge {
 public:
  FeedbackBridge() = default;
  FeedbackBridge(const FeedbackBridge&) = delete;
  FeedbackBridge& operator=(const FeedbackBridge&) = delete;
  ~FeedbackBridge();
  void start(const std::string& script, const std::string& port,
             const std::string& mode);
  void close();
  YAML::Node request(const std::string& command, int timeout_ms);

 private:
  int socket_ = -1;
  pid_t child_ = -1;
};
}  // namespace so102

#include "feedback_bridge.hpp"

#include <poll.h>
#include <signal.h>
#include <spawn.h>
#include <sys/socket.h>
#include <sys/wait.h>
#include <unistd.h>

#include <cerrno>
#include <chrono>
#include <stdexcept>
#include <system_error>

extern char** environ;
namespace so102 {
FeedbackBridge::~FeedbackBridge() { close(); }

void FeedbackBridge::start(const std::string& script, const std::string& port,
                           const std::string& mode) {
  close();
  int pair[2];
  if (socketpair(AF_UNIX, SOCK_STREAM | SOCK_CLOEXEC, 0, pair))
    throw std::system_error(errno, std::generic_category(),
                            "feedback socketpair");
  posix_spawn_file_actions_t actions;
  int rc = posix_spawn_file_actions_init(&actions);
  if (!rc) {
    rc = posix_spawn_file_actions_adddup2(&actions, pair[1], STDIN_FILENO);
    if (!rc)
      rc = posix_spawn_file_actions_adddup2(&actions, pair[1], STDOUT_FILENO);
    if (!rc) {
      const char* args[] = {"node", script.c_str(), port.c_str(), mode.c_str(),
                            nullptr};
      pid_t pid;
      rc = posix_spawnp(&pid, args[0], &actions, nullptr,
                        const_cast<char**>(args), environ);
      if (!rc) child_ = pid;
    }
    posix_spawn_file_actions_destroy(&actions);
  }
  ::close(pair[1]);
  socket_ = pair[0];
  if (rc) {
    close();
    throw std::system_error(rc, std::generic_category(),
                            "start Node.js feedback bridge");
  }
}

void FeedbackBridge::close() {
  if (socket_ >= 0) ::close(socket_);
  socket_ = -1;
  if (child_ > 0) {
    kill(child_, SIGKILL);  // Read-only child. Closing its fd releases the
                            // serial adapter.
    while (waitpid(child_, nullptr, 0) < 0 && errno == EINTR) {
    }
    child_ = -1;
  }
}

YAML::Node FeedbackBridge::request(const std::string& command, int timeout_ms) {
  using Clock = std::chrono::steady_clock;
  const auto deadline = Clock::now() + std::chrono::milliseconds(timeout_ms);
  auto line = command + "\n";
  if (send(socket_, line.data(), line.size(), MSG_NOSIGNAL | MSG_DONTWAIT) !=
      static_cast<ssize_t>(line.size()))
    throw std::runtime_error("Node feedback bridge disconnected");
  std::string reply;
  while (reply.size() < 4096) {
    auto ms =
        std::chrono::ceil<std::chrono::milliseconds>(deadline - Clock::now())
            .count();
    if (ms <= 0) break;
    pollfd pfd{socket_, POLLIN, 0};
    auto ready = poll(&pfd, 1, ms);
    if (ready < 0 && errno == EINTR) continue;
    if (ready == 0) break;
    char buf[1024];
    auto n = ready < 0 ? -1 : recv(socket_, buf, sizeof(buf), MSG_DONTWAIT);
    if (n < 0 && errno == EINTR) continue;
    if (n <= 0) throw std::runtime_error("Node feedback bridge disconnected");
    reply.append(buf, n);
    if (reply.back() == '\n') {
      auto rows = YAML::Load(reply);
      if (!rows.IsSequence() || rows.size() != 6)
        throw std::runtime_error("Invalid Node feedback frame");
      return rows;
    }
  }
  throw std::runtime_error(
      "Node feedback bridge response timed out or exceeded frame size");
}
}  // namespace so102

#include "sts_bus.hpp"

#include <fcntl.h>
#include <poll.h>
#include <sys/file.h>
#include <termios.h>
#include <unistd.h>

#include <cerrno>
#include <stdexcept>
#include <system_error>

namespace so102 {
Bus::~Bus() { close(); }
void Bus::close() {
  if (fd_ >= 0) ::close(fd_);
  fd_ = -1;
}
void Bus::open(const std::string& port) {
  close();
  fd_ = ::open(port.c_str(), O_RDWR | O_NONBLOCK | O_NOCTTY | O_CLOEXEC);
  if (fd_ < 0) throw std::system_error(errno, std::generic_category(), port);
  termios tty{};
  if (flock(fd_, LOCK_EX | LOCK_NB) || tcgetattr(fd_, &tty))
    throw std::system_error(errno, std::generic_category(), "claim STS port");
  cfmakeraw(&tty);
  tty.c_cflag |= CLOCAL | CREAD;
  tty.c_cflag &= ~(CSTOPB | CRTSCTS);
  if (cfsetspeed(&tty, B1000000) || tcsetattr(fd_, TCSANOW, &tty) || tcflush(fd_, TCIOFLUSH))
    throw std::system_error(errno, std::generic_category(), "configure STS port");
}

void Bus::transfer(uint8_t* data, size_t length, bool writing, Clock::time_point deadline) {
  while (length) {
    auto ms = std::chrono::ceil<std::chrono::milliseconds>(deadline - Clock::now()).count();
    if (ms <= 0) throw std::runtime_error("STS response timed out");
    pollfd pfd{fd_, static_cast<short>(writing ? POLLOUT : POLLIN), 0};
    int ready = poll(&pfd, 1, ms);
    if (ready < 0 && errno == EINTR) continue;
    if (ready == 0) throw std::runtime_error("STS response timed out");
    if (ready < 0 || (pfd.revents & (POLLERR | POLLHUP | POLLNVAL)))
      throw std::runtime_error("STS serial disconnected");
    auto n = writing ? ::write(fd_, data, length) : ::read(fd_, data, length);
    if (n < 0 && (errno == EAGAIN || errno == EINTR)) continue;
    if (n <= 0) throw std::runtime_error("STS transfer failed");
    length -= n;
    data += n;
  }
}

Bytes Bus::request(uint8_t id, uint8_t instruction, const Bytes& parameters, size_t response_size) {
  Bytes packet{255, 255, id, static_cast<uint8_t>(parameters.size() + 2), instruction};
  packet.insert(packet.end(), parameters.begin(), parameters.end());
  unsigned sum = 0;
  for (size_t i = 2; i < packet.size(); ++i) sum += packet[i];
  packet.push_back(static_cast<uint8_t>(~sum));
  auto deadline = Clock::now() + std::chrono::milliseconds(40);
  transfer(packet.data(), packet.size(), true, deadline);
  if (id == 254) return {};
  Bytes header(4);
  transfer(header.data(), header.size(), false, deadline);
  if (header[0] != 255 || header[1] != 255 || header[2] != id || header[3] < 2)
    throw std::runtime_error("Invalid STS header for ID " + std::to_string(id));
  Bytes reply(header[3]);
  transfer(reply.data(), reply.size(), false, deadline);
  sum = id + header[3];
  for (auto byte : reply) sum += byte;
  if ((sum & 255) != 255 || reply[0] != 0 || reply.size() != response_size + 2)
    throw std::runtime_error("STS checksum, alarm or response size error on ID " +
                             std::to_string(id));
  return {reply.begin() + 1, reply.end() - 1};
}

Bytes Bus::read(uint8_t id, uint8_t address, uint8_t length, bool extension) {
  auto result = request(id, extension ? 0x90 : 2, {address, length}, length + extension);
  if (extension) {
    if (result[0]) throw std::runtime_error("Extension read refused on ID " + std::to_string(id));
    result.erase(result.begin());
  }
  return result;
}
void Bus::write_extension(uint8_t id, uint8_t selector, const Bytes& data) {
  Bytes params{selector};
  params.insert(params.end(), data.begin(), data.end());
  if (request(id, 0x91, params, 1)[0])
    throw std::runtime_error("Extension write refused on ID " + std::to_string(id));
}
void Bus::broadcast(uint8_t instruction, const Bytes& params) {
  request(254, instruction, params, 0);
}
}  // namespace so102
